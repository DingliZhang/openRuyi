# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global abseil_version 20230802.1
%global protoc_dir     %{_libdir}/protobuf25

Name:           protobuf25-compiler
Version:        25.5
Release:        %autorelease
Summary:        Protocol Buffers 25 compiler for version-matched code generation
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://protobuf.dev/
VCS:            git:https://github.com/protocolbuffers/protobuf.git
#!RemoteAsset:  sha256:3cf7d5b17c4ff04fe9f038104e9d0cae6da09b8ce271c13e44f8ac69f51e4e0f
Source0:        https://codeload.github.com/protocolbuffers/protobuf/tar.gz/refs/tags/v%{version}#/protobuf-%{version}.tar.gz
#!RemoteAsset:  sha256:987ce98f02eefbaf930d6e38ab16aa05737234d7afbab2d5c4ea7adbe50c28ed
Source1:        https://codeload.github.com/abseil/abseil-cpp/tar.gz/refs/tags/%{abseil_version}#/abseil-cpp-%{abseil_version}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  pkgconfig(zlib)

Provides:       bundled(abseil-cpp) = %{abseil_version}
Provides:       bundled(utf8_range)

%description
The Protocol Buffers 25 compiler generates sources for applications that use
the corresponding Java runtime, such as Apache Hadoop. It comes with the
standard Protocol Buffers schema files and uses a versioned installation path.

%package        -n protobuf25-devel
Summary:        Development files for the Protocol Buffers 25 C++ runtime
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    -n protobuf25-devel
Headers, static libraries, and CMake configuration for consumers of the
Protocol Buffers 25 C++ API. This version installs in a private prefix so
it can coexist with the default Protocol Buffers development package.

%prep
%autosetup -n protobuf-%{version}
tar -xf %{SOURCE1} --strip-components=1 -C third_party/abseil-cpp
cp -p third_party/abseil-cpp/LICENSE LICENSE-abseil
cp -p third_party/utf8_range/LICENSE LICENSE-utf8_range

%build
%cmake -G Ninja \
    -DCMAKE_INSTALL_PREFIX=%{protoc_dir} \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_INSTALL_BINDIR=bin \
    -DCMAKE_INSTALL_INCLUDEDIR=include \
    -DCMAKE_CXX_STANDARD=17 \
    -DCMAKE_POSITION_INDEPENDENT_CODE=ON \
    -DCMAKE_SKIP_RPATH=ON \
    -DBUILD_SHARED_LIBS=OFF \
    -Dprotobuf_BUILD_TESTS=OFF \
    -Dprotobuf_BUILD_SHARED_LIBS=OFF \
    -Dprotobuf_ABSL_PROVIDER=module \
    -Dprotobuf_INSTALL=ON \
    -DABSL_ENABLE_INSTALL=ON \
    -DABSL_PROPAGATE_CXX_STD=ON
%cmake_build

%install
%cmake_install
install -d %{buildroot}%{_libexecdir}/protobuf25
ln -rs %{buildroot}%{protoc_dir}/bin/protoc %{buildroot}%{_libexecdir}/protobuf25/protoc

# Keep the compiler and standard schemas together.
find %{buildroot}%{protoc_dir}/include/google/protobuf -type f -name '*.proto' -printf '%p\n' | \
    LC_ALL=C sort | sed 's|^%{buildroot}||' > schemas.files

%check
test "$(%{buildroot}%{_libexecdir}/protobuf25/protoc --version)" = "libprotoc %{version}"
ldd %{buildroot}%{protoc_dir}/bin/protoc > %{__cmake_builddir}/protoc-dependencies.txt
! grep -E 'libabsl_.*\.so|not found' %{__cmake_builddir}/protoc-dependencies.txt
%{buildroot}%{protoc_dir}/bin/protoc \
    -I %{buildroot}%{protoc_dir}/include \
    --descriptor_set_out=%{__cmake_builddir}/empty.desc google/protobuf/empty.proto
test -s %{__cmake_builddir}/empty.desc

%files -f schemas.files
%doc README.md
%license LICENSE LICENSE-abseil LICENSE-utf8_range
%dir %{protoc_dir}
%{protoc_dir}/bin/
%{_libexecdir}/protobuf25/
%dir %{protoc_dir}/include
%dir %{protoc_dir}/include/google
%dir %{protoc_dir}/include/google/protobuf
%dir %{protoc_dir}/include/google/protobuf/compiler

%files -n protobuf25-devel
%license LICENSE LICENSE-abseil LICENSE-utf8_range
%{protoc_dir}/include/
%exclude %{protoc_dir}/include/google/protobuf/*.proto
%exclude %{protoc_dir}/include/google/protobuf/compiler/*.proto
%{protoc_dir}/lib/

%changelog
%autochangelog
