# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           netty-jni-util
Version:        0.0.12.Final
Release:        %autorelease
Summary:        JNI registration helpers for Netty native transports
License:        Apache-2.0
URL:            https://github.com/netty/netty-jni-util
VCS:            git:https://github.com/netty/netty-jni-util.git
#!RemoteAsset:  sha256:1a05a1e196fe0dc39b84006e283095e3238672eb0f2a293f4792c0f23bac1a84
Source0:        https://codeload.github.com/netty/netty-jni-util/tar.gz/refs/tags/netty-jni-util-%{version}#/netty-jni-util-%{version}.tar.gz

BuildRequires:  binutils
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  java-devel
BuildRequires:  ninja

%description
JNI registration and class lookup support for Netty native libraries.
Consumers link the position-independent archive into their JNI libraries.

%package devel
Summary:        Development files for Netty JNI utilities

%description devel
Headers and a position-independent static archive for linking the Netty JNI
utility functions directly into native transports.

%prep
%autosetup -n netty-jni-util-netty-jni-util-%{version}
# parsePackagePrefix uses dladdr on a private function to identify the
# calling transport. The helper must be linked into that transport.
sed -i 's/add_library(netty_jni_util SHARED/add_library(netty_jni_util STATIC/' CMakeLists.txt

%build
%cmake -G Ninja -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DCMAKE_POSITION_INDEPENDENT_CODE=ON
%cmake_build

%install
install -Dpm 0644 src/main/c/netty_jni_util.h %{buildroot}%{_includedir}/netty_jni_util.h
install -Dpm 0644 %{_vpath_builddir}/out/libnetty_jni_util.a %{buildroot}%{_libdir}/libnetty_jni_util.a

# Keep the native members of the fat LTO archives for downstream linkers.
objcopy --remove-section='.gnu.lto_*' %{buildroot}%{_libdir}/libnetty_jni_util.a

%files devel
%doc README.md
%license LICENSE.txt NOTICE.txt
%{_includedir}/netty_jni_util.h
%{_libdir}/libnetty_jni_util.a

%changelog
%autochangelog
