# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           arpack-ng
Version:        3.9.1
Release:        %autorelease
Summary:        Fortran library for large-scale eigenvalue problems
License:        BSD-3-Clause
URL:            https://github.com/opencollab/arpack-ng
VCS:            git:https://github.com/opencollab/arpack-ng.git
#!RemoteAsset:  sha256:f6641deb07fa69165b7815de9008af3ea47eb39b2bb97521fbf74c97aba6e844
Source0:        https://codeload.github.com/opencollab/arpack-ng/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildSystem:    cmake
BuildOption(conf):  -DICB=ON
BuildOption(conf):  -DTESTS=OFF

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gcc-fortran
BuildRequires:  pkgconfig(blas)
BuildRequires:  pkgconfig(lapack)

%description
ARPACK computes selected eigenvalues and eigenvectors of large sparse or
structured matrices using implicitly restarted Arnoldi and Lanczos methods.
This package provides the serial Fortran library and its C bindings.

%package        devel
Summary:        Development files for ARPACK
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers, library links, pkg-config and CMake metadata for developing
applications that use ARPACK.

%files
%doc README.md
%license COPYING
%{_libdir}/libarpack.so.2*

%files devel
%{_includedir}/arpack/
%{_libdir}/cmake/arpackng/
%{_libdir}/libarpack.so
%{_libdir}/pkgconfig/arpack.pc

%changelog
%autochangelog
