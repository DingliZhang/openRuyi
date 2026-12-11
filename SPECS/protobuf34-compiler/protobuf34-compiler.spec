# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global protoc_dir %{_libdir}/protobuf34

Name:           protobuf34-compiler
Version:        34.0
Release:        %autorelease
Summary:        Protocol Buffers 34 compiler
License:        BSD-3-Clause AND MIT
URL:            https://protobuf.dev/
VCS:            git:https://github.com/protocolbuffers/protobuf.git
#!RemoteAsset:  sha256:61c47fabb1190e0acb2d47e67f31baac05d9b4ce69d7d1b43f6c83744f83898e
Source0:        https://codeload.github.com/protocolbuffers/protobuf/tar.gz/refs/tags/v%{version}#/protobuf-%{version}.tar.gz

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

%changelog
%autochangelog
