# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           boringssl
Version:        0.20261208.0
Release:        %autorelease
Summary:        BoringSSL headers and position-independent static libraries
License:        Apache-2.0
URL:            https://boringssl.googlesource.com/boringssl/
VCS:            git:https://github.com/google/boringssl.git
#!RemoteAsset:  sha256:422f8e945310dfb2100521335623739108501440eb2ebdefc0bb68f060a695f6
Source0:        https://codeload.github.com/google/boringssl/tar.gz/refs/tags/%{version}#/boringssl-%{version}.tar.gz

BuildRequires:  binutils
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  perl
BuildRequires:  pkg-config

%description
BoringSSL is an implementation of TLS and cryptographic primitives.
Its headers and static libraries are installed in private directories
for applications that support the corresponding BoringSSL revision.

%package devel
Summary:        Development files for BoringSSL

%description devel
BoringSSL headers and position-independent static libraries for applications
that support this BoringSSL revision.

%prep
%autosetup -n boringssl-%{version}

%build
# Preserve compiler diagnostics without making GCC 16 optimization warnings fatal.
export CXXFLAGS="%{build_cxxflags} -Wno-error=maybe-uninitialized -Wno-error=array-bounds"
%cmake -G Ninja \
    -DBUILD_SHARED_LIBS=OFF \
    -DCMAKE_POSITION_INDEPENDENT_CODE=ON \
    -DBUILD_TESTING=OFF
%cmake_build --target crypto ssl

%install
mkdir -p %{buildroot}%{_includedir}/boringssl %{buildroot}%{_libdir}/boringssl
cp -a include/openssl %{buildroot}%{_includedir}/boringssl/
install -pm 0644 %{_vpath_builddir}/lib{crypto,ssl}.a %{buildroot}%{_libdir}/boringssl/

# Keep the native members of the fat LTO archives for downstream linkers.
for archive in %{buildroot}%{_libdir}/boringssl/*.a; do
    objcopy --remove-section='.gnu.lto_*' "$archive"
done

%files devel
%doc README.md INCORPORATING.md
%license LICENSE
%{_includedir}/boringssl/
%{_libdir}/boringssl/

%changelog
%autochangelog
