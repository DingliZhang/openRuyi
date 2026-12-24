# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           libfixposix
Version:        0.5.1
Release:        %autorelease
Summary:        Portable wrappers for POSIX system calls
License:        BSL-1.0
URL:            https://github.com/sionescu/libfixposix
VCS:            git:https://github.com/sionescu/libfixposix.git
#!RemoteAsset:  sha256:5d9d3d321d4c7302040389c43f966a70d180abb58d1d7df370f39e0d402d50d4
Source0:        https://codeload.github.com/sionescu/libfixposix/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildSystem:    autotools

BuildOption(conf):  --disable-static

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  libtool
BuildRequires:  make

%description
LibFixPOSIX provides a consistent C interface to system calls across
POSIX platforms, including process creation, file descriptors and signals.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers and development libraries for programs that use LibFixPOSIX.

%prep
%autosetup

%conf -p
autoreconf -fi

%install -a
rm -f %{buildroot}%{_libdir}/libfixposix.la

%files
%doc README.md
%license LICENCE
%{_libdir}/libfixposix.so.*

%files devel
%{_includedir}/lfp.h
%{_includedir}/lfp/
%{_libdir}/libfixposix.so
%{_libdir}/pkgconfig/libfixposix.pc

%changelog
%autochangelog
