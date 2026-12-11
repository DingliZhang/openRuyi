# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global flavor @BUILD_FLAVOR@%{nil}
%global protobuf_version 34.0
%global java_version 4.%{protobuf_version}
%global protoc_dir %{_libdir}/protobuf34

%if "%{flavor}" == "java"
Name:           protobuf34-java
Version:        %{java_version}
Summary:        Protocol Buffers 34 Java runtime libraries
%else
Name:           protobuf34-compiler
Version:        %{protobuf_version}
Summary:        Protocol Buffers 34 compiler
%endif
Release:        %autorelease
License:        BSD-3-Clause AND MIT
URL:            https://protobuf.dev/
VCS:            git:https://github.com/protocolbuffers/protobuf.git
#!RemoteAsset:  sha256:61c47fabb1190e0acb2d47e67f31baac05d9b4ce69d7d1b43f6c83744f83898e
Source0:        https://codeload.github.com/protocolbuffers/protobuf/tar.gz/refs/tags/v%{protobuf_version}#/protobuf-%{protobuf_version}.tar.gz

%if "%{flavor}" == "java"
#!RemoteAsset:  sha256:ee127e8c7cfe3f9413ce8839a60ab898cd5fa3abc2a06943da70349cbf887c8d
Source1:        https://maven.aliyun.com/repository/central/com/google/protobuf/protobuf-java/%{java_version}/protobuf-java-%{java_version}.pom
#!RemoteAsset:  sha256:bfea521776a24566eb6f976853d085ff98797037bf6ce3455e93d7e978afc119
Source2:        https://maven.aliyun.com/repository/central/com/google/protobuf/protobuf-javalite/%{java_version}/protobuf-javalite-%{java_version}.pom
#!RemoteAsset:  sha256:94dc7dfef2bd2b94ac0684555281ace0514d7884f5a0397b3fa9ccbbf03c0099
Source3:        https://maven.aliyun.com/repository/central/com/google/protobuf/protobuf-java-util/%{java_version}/protobuf-java-util-%{java_version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -f -- -f java/pom.xml

BuildRequires:  ant
BuildRequires:  maven-local
BuildRequires:  protobuf34-compiler = %{protobuf_version}
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)

%description
The Protocol Buffers 34 Java runtime includes the full and lite libraries,
the message utility classes, and the Java source archives used by HBase.

%prep
%autosetup -n protobuf-%{protobuf_version}

# Use the POMs published from this release's Bazel templates.
cp -p %{SOURCE1} java/core/pom.xml
cp -p %{SOURCE2} java/lite/pom.xml
cp -p %{SOURCE3} java/util/pom.xml
%pom_disable_module kotlin java
%pom_disable_module kotlin-lite java
%pom_remove_plugin :animal-sniffer-maven-plugin java

# Align Maven's compile scope with the implementation inputs in util/BUILD.bazel.
%pom_xpath_remove 'pom:dependencies/pom:dependency[pom:scope="runtime"]/pom:scope' java/util
for module in core lite util; do
    %pom_xpath_set pom:packaging bundle "java/$module"
    %pom_add_plugin org.apache.maven.plugins:maven-source-plugin "java/$module"
done

# The lite artifact uses the same list of runtime sources as the official Bazel build.
sed -n '/^LITE_SRCS = \[/,/^\]/s/^[[:blank:]]*"\([^"]*\.java\)".*/\1/p' java/core/BUILD.bazel > lite-sources.list
test -s lite-sources.list
while IFS= read -r source; do
    install -Dpm0644 "java/core/$source" "java/lite/$source"
done < lite-sources.list

%build -p
for module in core lite; do
    ant -f "java/$module/generate-sources-build.xml" \
        -Dprotoc=%{_libexecdir}/protobuf34/protoc \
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
jar tf java/core/target/protobuf-java-%{java_version}.jar > core-contents
grep -Fx 'com/google/protobuf/DescriptorProtos.class' core-contents
grep -Fx 'google/protobuf/descriptor.proto' core-contents
jar tf java/core/target/protobuf-java-%{java_version}-sources.jar > core-source-contents
grep -Fx 'com/google/protobuf/DescriptorProtos.java' core-source-contents
grep -Fx 'com/google/protobuf/JavaEditionDefaults.java' core-source-contents
jar tf java/lite/target/protobuf-javalite-%{java_version}.jar > lite-contents
grep -Fx 'com/google/protobuf/GeneratedMessageLite.class' lite-contents
jar tf java/util/target/protobuf-java-util-%{java_version}.jar > util-contents
grep -Fx 'com/google/protobuf/util/JsonFormat.class' util-contents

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
The Protocol Buffers 34 compiler generates sources for applications that use
the corresponding Java runtime, including Apache HBase.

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
install -d %{buildroot}%{_libexecdir}/protobuf34
ln -rs %{buildroot}%{protoc_dir}/bin/protoc %{buildroot}%{_libexecdir}/protobuf34/protoc
find src/google/protobuf -type f -name '*.proto' -printf '%%P\n' | while IFS= read -r schema; do
    install -Dpm0644 "src/google/protobuf/$schema" "%{buildroot}%{protoc_dir}/include/google/protobuf/$schema"
done

%check
protoc=%{buildroot}%{_libexecdir}/protobuf34/protoc
test "$("$protoc" --version)" = "libprotoc %{version}"
"$protoc" -I %{buildroot}%{protoc_dir}/include --descriptor_set_out=empty.desc google/protobuf/empty.proto
test -s empty.desc

%files
%doc README.md
%license LICENSE LICENSE-utf8_range
%{protoc_dir}/
%{_libexecdir}/protobuf34/
%endif

%changelog
%autochangelog
