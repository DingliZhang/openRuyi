# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global protobuf_version 25.5
%global java_version 3.%{protobuf_version}
%global protoc_dir   %{_libdir}/protobuf-25

Name:           protobuf-25
Version:        %{protobuf_version}
Release:        %autorelease
Summary:        Protocol Buffers 25 compiler and Java runtime
License:        BSD-3-Clause
URL:            https://protobuf.dev/
VCS:            git:https://github.com/protocolbuffers/protobuf.git
#!RemoteAsset:  sha256:3cf7d5b17c4ff04fe9f038104e9d0cae6da09b8ce271c13e44f8ac69f51e4e0f
Source0:        https://codeload.github.com/protocolbuffers/protobuf/tar.gz/refs/tags/v%{protobuf_version}#/protobuf-%{protobuf_version}.tar.gz

BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  java/pom.xml

BuildRequires:  binutils
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  maven-local
BuildRequires:  ninja
BuildRequires:  pkgconfig(absl_base)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.guava:guava-testlib)
BuildRequires:  mvn(com.google.j2objc:j2objc-annotations)
BuildRequires:  mvn(com.google.truth:truth)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.mockito:mockito-core)

%description
Protocol Buffers encodes structured data for interchange between applications.
This version is used by Hadoop and other programs with Protobuf 25 schemas.

%package        compiler
Summary:        Protocol Buffers 25 compiler
License:        BSD-3-Clause AND MIT
Provides:       bundled(utf8_range)

%description    compiler
The Protocol Buffers 25 compiler and standard schema files.

%package        devel
Summary:        C++ development files for Protocol Buffers 25
License:        BSD-3-Clause AND MIT
Requires:       %{name}-compiler%{?_isa} = %{protobuf_version}-%{release}
Requires:       pkgconfig(absl_base)
Requires:       pkgconfig(zlib)

%description    devel
Headers, libraries, and CMake configuration for the Protocol Buffers 25
C++ API.

%package        java
Version:        %{java_version}
BuildArch:      noarch
Summary:        Java runtime and utilities for Protocol Buffers 25

%description    java
The Java runtime, lite runtime, JSON conversion utilities, and Maven BOM
for Protocol Buffers 25.

%prep
%autosetup -n protobuf-%{protobuf_version}
cp -p third_party/utf8_range/LICENSE LICENSE-utf8_range
# Include the declaration used by the UTF-8 implementation with newer Abseil.
sed -i '/^#include <cstdint>/a #include <cstring>' third_party/utf8_range/utf8_validity.cc

# Kotlin artifacts use a separate compiler that is outside this Java build.
%pom_disable_module kotlin java
%pom_disable_module kotlin-lite java
%pom_remove_plugin -r :animal-sniffer-maven-plugin java
%pom_xpath_set "pom:configuration/pom:source[text()='1.7']" 8 java
%pom_xpath_set "pom:configuration/pom:target[text()='1.7']" 8 java

# DescriptorsTest uses the retention schema omitted from the Maven generator.
sed -i '/unittest_custom_options.proto/{p;s/unittest_custom_options.proto/unittest_retention.proto/;}' java/core/generate-test-sources-build.xml

%ifarch riscv64
# Parsing 400,000 extension values exceeds the 10 s limit on shared RISC-V
# builders. Keep the input size, value assertions and a bounded timeout.
sed -i 's/MAX_PARSE_TIME_MS = 10_000L/MAX_PARSE_TIME_MS = 60_000L/' \
    java/core/src/test/java/com/google/protobuf/TextFormatPerformanceTest.java
%endif

%build -p
%cmake -G Ninja \
    -DCMAKE_INSTALL_PREFIX=%{protoc_dir} \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_CXX_STANDARD=17 \
    -DCMAKE_POSITION_INDEPENDENT_CODE=ON \
    -DCMAKE_SKIP_RPATH=ON \
    -DBUILD_SHARED_LIBS=OFF \
    -Dprotobuf_ABSL_PROVIDER=package \
    -Dprotobuf_BUILD_TESTS=OFF \
    -Dprotobuf_BUILD_SHARED_LIBS=OFF
%cmake_build
ln -s %{__cmake_builddir}/protoc protoc
%mvn_compat_version 'com.google.protobuf:*' %{java_version}
%mvn_package 'com.google.protobuf:*' java

%install -a
%cmake_install
install -d %{buildroot}%{_libexecdir}/protobuf-25
ln -rs %{buildroot}%{protoc_dir}/bin/protoc %{buildroot}%{_libexecdir}/protobuf-25/protoc
find %{buildroot}%{protoc_dir}/include/google/protobuf -name '*.proto' -print | \
    LC_ALL=C sort | sed 's|^%{buildroot}||' > schemas.files

# Keep the native members of the fat LTO archives for downstream linkers.
for archive in %{buildroot}%{protoc_dir}/lib/*.a; do
    objcopy --remove-section='.gnu.lto_*' "$archive"
done

%files java -f .mfiles-java
%doc java/README.md
%license LICENSE

%files compiler -f schemas.files
%doc README.md
%license LICENSE LICENSE-utf8_range
%dir %{protoc_dir}
%{protoc_dir}/bin/
%{_libexecdir}/protobuf-25/
%dir %{protoc_dir}/include
%dir %{protoc_dir}/include/google
%dir %{protoc_dir}/include/google/protobuf
%dir %{protoc_dir}/include/google/protobuf/compiler

%files devel
%license LICENSE LICENSE-utf8_range
%{protoc_dir}/include/
%exclude %{protoc_dir}/include/google/protobuf/*.proto
%exclude %{protoc_dir}/include/google/protobuf/compiler/*.proto
%{protoc_dir}/lib/

%changelog
%autochangelog
