# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global abseil_commit  76bb24329e8bf5f39704eb10d21b9a80befa7c81
%global abseil_version 20250512.1
%global protoc_dir     %{_libdir}/protobuf34

Name:           protobuf34-compiler
Version:        34.0
Release:        %autorelease
Summary:        Protocol Buffers 34 compiler for version-matched code generation
License:        BSD-3-Clause AND Apache-2.0 AND MIT
URL:            https://protobuf.dev/
VCS:            git:https://github.com/protocolbuffers/protobuf.git
#!RemoteAsset:  sha256:61c47fabb1190e0acb2d47e67f31baac05d9b4ce69d7d1b43f6c83744f83898e
Source0:        https://codeload.github.com/protocolbuffers/protobuf/tar.gz/refs/tags/v%{version}#/protobuf-%{version}.tar.gz
#!RemoteAsset:  sha256:ed8f7d9f39139c449e79fd19765e23c96fdb774172d32d191323d3e3ea06e5ff
Source1:        https://codeload.github.com/abseil/abseil-cpp/tar.gz/%{abseil_commit}#/abseil-cpp-%{abseil_version}.tar.gz
Patch0:         0001-Use-the-bundled-abseil-source-tree.patch

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  pkgconfig(zlib)

Provides:       bundled(abseil-cpp) = %{abseil_version}
Provides:       bundled(utf8_range)

%description
The Protocol Buffers 34 compiler generates sources for applications that use
the corresponding Java runtime, such as Apache HBase. It comes with the
standard Protocol Buffers schema files and uses a versioned installation path.

%prep
%autosetup -n protobuf-%{version} -p1
mkdir -p third_party/abseil-cpp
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
    -Dprotobuf_LOCAL_DEPENDENCIES_ONLY=ON \
    -Dprotobuf_INSTALL=OFF \
    -DABSL_PROPAGATE_CXX_STD=ON
%cmake_build

%install
install -Dpm0755 %{__cmake_builddir}/protoc %{buildroot}%{protoc_dir}/bin/protoc
install -d %{buildroot}%{_libexecdir}/protobuf34
ln -rs %{buildroot}%{protoc_dir}/bin/protoc %{buildroot}%{_libexecdir}/protobuf34/protoc

# Install only the standard schema files needed as compiler inputs. The
# compiler links Protobuf and abseil statically, so no C++ development files
# are required in this package.
find src/google/protobuf -type f -name '*.proto' -printf '%%P\n' | while IFS= read -r schema; do
    install -Dpm0644 "src/google/protobuf/${schema}"         "%{buildroot}%{protoc_dir}/include/google/protobuf/${schema}"
done
find %{buildroot}%{protoc_dir}/include -type f -name '*.proto' -printf '%%p\n' | \
    LC_ALL=C sort | sed 's|^%{buildroot}||' > schemas.files

%check
test "$(%{buildroot}%{_libexecdir}/protobuf34/protoc --version)" = "libprotoc %{version}"
ldd %{buildroot}%{protoc_dir}/bin/protoc > %{__cmake_builddir}/protoc-dependencies.txt
! grep -E 'libabsl_.*\.so|libprotobuf.*\.so|not found' %{__cmake_builddir}/protoc-dependencies.txt
%{buildroot}%{protoc_dir}/bin/protoc \
    -I %{buildroot}%{protoc_dir}/include \
    --descriptor_set_out=%{__cmake_builddir}/empty.desc google/protobuf/empty.proto
test -s %{__cmake_builddir}/empty.desc

%files -f schemas.files
%doc README.md
%license LICENSE LICENSE-abseil LICENSE-utf8_range
%dir %{protoc_dir}
%{protoc_dir}/bin/
%{_libexecdir}/protobuf34/
%dir %{protoc_dir}/include
%dir %{protoc_dir}/include/google
%dir %{protoc_dir}/include/google/protobuf

%changelog
%autochangelog
