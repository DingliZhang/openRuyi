# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global flavor @BUILD_FLAVOR@%{nil}
%global java_version 3.%{version}
%global protoc_dir   %{_libdir}/protobuf25

Name:           protobuf25
Version:        25.5
Release:        %autorelease
Summary:        Protocol Buffers 25 compiler and Java runtime
License:        BSD-3-Clause
URL:            https://protobuf.dev/
VCS:            git:https://github.com/protocolbuffers/protobuf.git
#!RemoteAsset:  sha256:3cf7d5b17c4ff04fe9f038104e9d0cae6da09b8ce271c13e44f8ac69f51e4e0f
Source0:        https://codeload.github.com/protocolbuffers/protobuf/tar.gz/refs/tags/v%{version}#/protobuf-%{version}.tar.gz

%if "%{flavor}" == "java"
BuildArch:      noarch
BuildSystem:    maven
# Unit tests also require Truth and Guava testing libraries.
BuildOption(build):  -j -f -- -f java/pom.xml -Dprotoc=%{_libexecdir}/protobuf25/protoc -Dmaven.compiler.source=8 -Dmaven.compiler.target=8

BuildRequires:  maven-local
BuildRequires:  protobuf25-compiler = %{version}
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.j2objc:j2objc-annotations)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
%else
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  pkgconfig(absl_base)
BuildRequires:  pkgconfig(zlib)
%endif

%description
Protocol Buffers encodes structured data for interchange between applications.
This version is used by Hadoop and other programs with Protobuf 25 schemas.

%if "%{flavor}" == "java"
%package        java
Version:        %{java_version}
Summary:        Java runtime and utilities for Protocol Buffers 25

%description    java
The Java runtime, lite runtime, JSON conversion utilities, and Maven BOM
for Protocol Buffers 25.
%else
%package        compiler
Summary:        Protocol Buffers 25 compiler
License:        BSD-3-Clause AND MIT
Provides:       bundled(utf8_range)

%description    compiler
The Protocol Buffers 25 compiler and standard schema files.

%package        devel
Summary:        C++ development files for Protocol Buffers 25
License:        BSD-3-Clause AND MIT
Requires:       %{name}-compiler%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(absl_base)
Requires:       pkgconfig(zlib)

%description    devel
Headers, libraries, and CMake configuration for the Protocol Buffers 25 C++ API.
%endif

%prep
%autosetup -n protobuf-%{version}

%if "%{flavor}" == "java"
# Kotlin artifacts use a separate compiler that is outside this Java build.
%pom_disable_module kotlin java
%pom_disable_module kotlin-lite java
%pom_remove_plugin -r :animal-sniffer-maven-plugin java

%build -p
%mvn_compat_version 'com.google.protobuf:*' %{java_version}
%mvn_package 'com.google.protobuf:*' java

%check
jar tf java/core/target/protobuf-java-%{java_version}.jar > protobuf-contents
grep -Fx 'com/google/protobuf/DescriptorProtos.class' protobuf-contents
grep -Fx 'google/protobuf/descriptor.proto' protobuf-contents
jar tf java/lite/target/protobuf-javalite-%{java_version}.jar | grep -Fx 'com/google/protobuf/GeneratedMessageLite.class'
jar tf java/util/target/protobuf-java-util-%{java_version}.jar | grep -Fx 'com/google/protobuf/util/JsonFormat.class'

%files java -f .mfiles-java
%doc java/README.md
%license LICENSE
%else
cp -p third_party/utf8_range/LICENSE LICENSE-utf8_range
# Include the declaration used by the UTF-8 implementation with newer Abseil.
sed -i '/^#include <cstdint>/a #include <cstring>' third_party/utf8_range/utf8_validity.cc

%build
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

%install
%cmake_install
install -d %{buildroot}%{_libexecdir}/protobuf25
ln -rs %{buildroot}%{protoc_dir}/bin/protoc %{buildroot}%{_libexecdir}/protobuf25/protoc
find %{buildroot}%{protoc_dir}/include/google/protobuf -name '*.proto' -print | \
    LC_ALL=C sort | sed 's|^%{buildroot}||' > schemas.files

%check
protoc=%{buildroot}%{_libexecdir}/protobuf25/protoc
test "$("$protoc" --version)" = "libprotoc %{version}"
"$protoc" -I %{buildroot}%{protoc_dir}/include --descriptor_set_out=empty.desc google/protobuf/empty.proto
test -s empty.desc

%files compiler -f schemas.files
%doc README.md
%license LICENSE LICENSE-utf8_range
%dir %{protoc_dir}
%{protoc_dir}/bin/
%{_libexecdir}/protobuf25/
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
%endif

%changelog
%autochangelog
