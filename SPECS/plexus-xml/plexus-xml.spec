# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1

Name:           plexus-xml
Version:        3.1.2
Release:        %autorelease
Summary:        Plexus XML processing utilities
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-xml
#!RemoteAsset:  sha256:7fc7ec31f9ae1f126cf77f4b678772ff68e2177d19fc178a53e9046cfc7ad02a
Source0:        https://codeload.github.com/codehaus-plexus/plexus-xml/tar.gz/refs/tags/plexus-xml-%{version}#/plexus-xml-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif

%description
Plexus XML processing utilities.

%prep
%autosetup -n plexus-xml-plexus-xml-%{version}

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
