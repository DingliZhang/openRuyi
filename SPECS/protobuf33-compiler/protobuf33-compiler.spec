# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global flavor @BUILD_FLAVOR@%{nil}
%global protobuf_version 33.0
%global java_version 4.%{protobuf_version}
%global protoc_dir %{_libdir}/protobuf33

%if "%{flavor}" == "java"
Name:           protobuf33-java
Version:        %{java_version}
Summary:        Protocol Buffers 33 Java runtime libraries
%else
Name:           protobuf33-compiler
Version:        %{protobuf_version}
Summary:        Protocol Buffers 33 compiler
%endif
Release:        %autorelease
License:        BSD-3-Clause AND MIT
URL:            https://protobuf.dev/
VCS:            git:https://github.com/protocolbuffers/protobuf.git
#!RemoteAsset:  sha256:b6b03fbaa3a90f3d4f2a3fa4ecc41d7cd0326f92fcc920a7843f12206c8d52cd
Source0:        https://codeload.github.com/protocolbuffers/protobuf/tar.gz/refs/tags/v%{protobuf_version}#/protobuf-%{protobuf_version}.tar.gz
Source4:        wire-probe.proto

%if "%{flavor}" == "java"
#!RemoteAsset:  sha256:fe12c639b4609ae2c01fc60e769d945002d4e06a4ce36f3fcd619e610d2a1685
Source1:        https://repo.maven.apache.org/maven2/com/google/protobuf/protobuf-java/%{java_version}/protobuf-java-%{java_version}.pom
#!RemoteAsset:  sha256:63721ea52dd95e1987d8af5e66f60f74519d7cbd4ab767231513c00ad2f3caae
Source2:        https://repo.maven.apache.org/maven2/com/google/protobuf/protobuf-javalite/%{java_version}/protobuf-javalite-%{java_version}.pom
#!RemoteAsset:  sha256:d7d697f46565424526e774d65e5ea9da095831b4c5df551e24d3778fe9a84032
Source3:        https://repo.maven.apache.org/maven2/com/google/protobuf/protobuf-java-util/%{java_version}/protobuf-java-util-%{java_version}.pom
Source5:        RuntimeSmoke.java
Source6:        JsonSmoke.java
BuildArch:      noarch
BuildSystem:    maven
# Restore the Bazel test source and dependency configuration once Truth and
# Mockito are available. The generated-code tests below exercise both runtimes.
BuildOption(build):  -j -f -- -f java/pom.xml

BuildRequires:  ant
BuildRequires:  maven-local
BuildRequires:  protobuf33-compiler = %{protobuf_version}
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)

%description
The Protocol Buffers 33 Java runtime includes full and lite libraries, JSON
utilities, and source archives. The artifacts match the compiler used for
Spark Connect.

%prep
%autosetup -n protobuf-%{protobuf_version}

# Use the POMs published from this release's Bazel templates.
cp -p %{SOURCE1} java/core/pom.xml
cp -p %{SOURCE2} java/lite/pom.xml
cp -p %{SOURCE3} java/util/pom.xml
%pom_disable_module kotlin java
%pom_disable_module kotlin-lite java
%pom_remove_plugin :animal-sniffer-maven-plugin java

# Align Maven's compile scope with the source inputs in util/BUILD.bazel.
%pom_xpath_remove 'pom:dependencies/pom:dependency[pom:scope="runtime"]/pom:scope' java/util
for module in core lite util; do
    %pom_xpath_set pom:packaging bundle "java/$module"
    %pom_add_plugin org.apache.maven.plugins:maven-source-plugin "java/$module"
done

# The lite artifact uses the release's own Bazel source list.
sed -n '/^LITE_SRCS = \[/,/^\]/s/^[[:blank:]]*"\([^"]*\.java\)".*/\1/p' java/core/BUILD.bazel > lite-sources.list
test -s lite-sources.list
while IFS= read -r source; do
    install -Dpm0644 "java/core/$source" "java/lite/$source"
done < lite-sources.list

%build -p
for module in core lite; do
    ant -f "java/$module/generate-sources-build.xml" \
        -Dprotoc=%{_libexecdir}/protobuf33/protoc \
        -Dprotobuf.source.dir="$PWD/src" \
        -Dprotobuf.java_source.dir="$PWD/java/core/src/main/resources" \
        -Dgenerated.sources.dir="$PWD/java/$module/src/main/java"
    for schema in any api descriptor duration empty field_mask source_context struct timestamp type wrappers; do
        install -Dpm0644 "src/google/protobuf/$schema.proto" "java/$module/src/main/resources/google/protobuf/$schema.proto"
    done
done
install -Dpm0644 java/core/src/main/resources/google/protobuf/java_features.proto java/lite/src/main/resources/google/protobuf/java_features.proto
install -Dpm0644 src/google/protobuf/compiler/plugin.proto java/core/src/main/resources/google/protobuf/compiler/plugin.proto
%mvn_compat_version 'com.google.protobuf:*' %{java_version}

%check
core_jar=java/core/target/protobuf-java-%{java_version}.jar
lite_jar=java/lite/target/protobuf-javalite-%{java_version}.jar
util_jar=java/util/target/protobuf-java-util-%{java_version}.jar
jar tf "$core_jar" > core-contents
grep -Fx 'google/protobuf/descriptor.proto' core-contents
jar tf java/core/target/protobuf-java-%{java_version}-sources.jar > core-sources
grep -Fx 'com/google/protobuf/DescriptorProtos.java' core-sources
grep -Fx 'com/google/protobuf/JavaEditionDefaults.java' core-sources

mkdir -p probe/full probe/lite
protoc=%{_libexecdir}/protobuf33/protoc
test "$("$protoc" --version)" = "libprotoc %{protobuf_version}"
"$protoc" --proto_path=%{_sourcedir} --java_out=probe/full %{SOURCE4}
"$protoc" --proto_path=%{_sourcedir} --java_out=lite:probe/lite %{SOURCE4}
javac -classpath "$core_jar" -d probe/full probe/full/openruyi/probe/WireProbe.java %{SOURCE5}
javac -classpath "$lite_jar" -d probe/lite probe/lite/openruyi/probe/WireProbe.java %{SOURCE5}
java -classpath "probe/full:$core_jar" RuntimeSmoke
java -classpath "probe/lite:$lite_jar" RuntimeSmoke
gson_jar=$(xmvn-resolve com.google.code.gson:gson)
test -f "$gson_jar"
javac -classpath "probe/full:$core_jar:$util_jar:$gson_jar" -d probe/full %{SOURCE6}
java -classpath "probe/full:$core_jar:$util_jar:$gson_jar" JsonSmoke

%files -f .mfiles
%doc README.md
%license LICENSE

%else

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  pkgconfig(absl_base)
BuildRequires:  pkgconfig(zlib)

Provides:       bundled(utf8_range)

%description
The Protocol Buffers 33 compiler generates sources for applications using
the corresponding Java runtime.

%prep
%autosetup -n protobuf-%{version}
cp -p third_party/utf8_range/LICENSE LICENSE-utf8_range

%build
%cmake -G Ninja \
    -DCMAKE_CXX_STANDARD=17 \
    -DBUILD_SHARED_LIBS=OFF \
    -Dprotobuf_BUILD_TESTS=OFF \
    -Dprotobuf_BUILD_SHARED_LIBS=OFF \
    -Dprotobuf_LOCAL_DEPENDENCIES_ONLY=ON \
    -Dprotobuf_INSTALL=OFF
%cmake_build --target protoc

%install
install -Dpm0755 %{__cmake_builddir}/protoc %{buildroot}%{protoc_dir}/bin/protoc
install -d %{buildroot}%{_libexecdir}/protobuf33
ln -rs %{buildroot}%{protoc_dir}/bin/protoc %{buildroot}%{_libexecdir}/protobuf33/protoc
find src/google/protobuf -type f -name '*.proto' -printf '%%P\n' | while IFS= read -r schema; do
    install -Dpm0644 "src/google/protobuf/$schema" "%{buildroot}%{protoc_dir}/include/google/protobuf/$schema"
done

%check
protoc=%{buildroot}%{_libexecdir}/protobuf33/protoc
test "$("$protoc" --version)" = "libprotoc %{version}"
"$protoc" -I %{buildroot}%{protoc_dir}/include --descriptor_set_out=empty.desc google/protobuf/empty.proto
test -s empty.desc
mkdir -p probe
"$protoc" --proto_path=%{_sourcedir} --java_out=probe %{SOURCE4}
test -s probe/openruyi/probe/WireProbe.java

%files
%doc README.md
%license LICENSE LICENSE-utf8_range
%{protoc_dir}/
%{_libexecdir}/protobuf33/
%endif

%changelog
%autochangelog
