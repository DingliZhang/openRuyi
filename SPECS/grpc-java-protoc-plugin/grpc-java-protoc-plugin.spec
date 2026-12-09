# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           grpc-java-protoc-plugin
Version:        1.53.0
Release:        %autorelease
Summary:        Protocol Buffers compiler plugin for generating Java gRPC stubs
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://grpc.io/docs/languages/java/
VCS:            git:https://github.com/grpc/grpc-java.git
#!RemoteAsset:  sha256:fd0a649d03a8da06746814f414fb4d36c1b2f34af2aad4e19ae43f7c4bd6f15e
Source0:        https://codeload.github.com/grpc/grpc-java/tar.gz/refs/tags/v%{version}#/grpc-java-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  protobuf25-devel
BuildRequires:  pkgconfig(zlib)

Provides:       bundled(abseil-cpp) = 20230802.1
Provides:       bundled(protobuf) = 25.5
Provides:       bundled(utf8_range)

%description
The gRPC Java code generator is a native plugin for the Protocol Buffers
compiler. It generates Java service and client stubs from protobuf service
definitions.

%prep
%autosetup -n grpc-java-%{version}

# Build the two code generator translation units against the packaged SDK.
cat > CMakeLists.txt <<'CMAKE'
cmake_minimum_required(VERSION 3.19)
project(GrpcJavaProtoc LANGUAGES CXX)

find_package(Protobuf CONFIG REQUIRED)
add_executable(protoc-gen-grpc-java
    compiler/src/java_plugin/cpp/java_plugin.cpp
    compiler/src/java_plugin/cpp/java_generator.cpp)
target_compile_features(protoc-gen-grpc-java PRIVATE cxx_std_17)
target_link_libraries(protoc-gen-grpc-java PRIVATE protobuf::libprotoc protobuf::libprotobuf)
CMAKE

%build
%cmake -G Ninja \
    -DCMAKE_PREFIX_PATH=%{_libdir}/protobuf25 \
    -DCMAKE_SKIP_RPATH=ON
%cmake_build

%install
install -Dpm 0755 %{__cmake_builddir}/protoc-gen-grpc-java %{buildroot}%{_bindir}/protoc-gen-grpc-java
install -pm 0644 %{_licensedir}/protobuf25-devel/LICENSE LICENSE-protobuf
install -pm 0644 %{_licensedir}/protobuf25-devel/LICENSE-abseil LICENSE-abseil
install -pm 0644 %{_licensedir}/protobuf25-devel/LICENSE-utf8_range LICENSE-utf8_range

%check
install -d %{__cmake_builddir}/generated
cat > %{__cmake_builddir}/smoke.proto <<'PROTO'
syntax = "proto3";
option java_package = "cn.openruyi.grpc";
message Greeting { string name = 1; }
service Greeter { rpc SayHello(Greeting) returns (Greeting); }
PROTO
%{_libexecdir}/protobuf25/protoc -I %{__cmake_builddir} \
    --plugin=protoc-gen-grpc-java=%{buildroot}%{_bindir}/protoc-gen-grpc-java \
    --grpc-java_out=%{__cmake_builddir}/generated %{__cmake_builddir}/smoke.proto
grep -F 'class GreeterGrpc' %{__cmake_builddir}/generated/cn/openruyi/grpc/GreeterGrpc.java

%files
%license LICENSE LICENSE-protobuf LICENSE-abseil LICENSE-utf8_range
%{_bindir}/protoc-gen-grpc-java

%changelog
%autochangelog
