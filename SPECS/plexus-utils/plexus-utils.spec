# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven plugins require this API before maven-local is available.
%bcond bootstrap 1

Name:           plexus-utils
Version:        4.3.0
Release:        %autorelease
Summary:        Version 4 utility classes for Plexus
License:        Apache-1.1 AND Apache-2.0 AND BSD-3-Clause AND LicenseRef-openRuyi-Public-Domain
URL:            https://codehaus-plexus.github.io/plexus-utils/
VCS:            git:https://github.com/codehaus-plexus/plexus-utils.git
#!RemoteAsset:  sha256:a5bd07400c5cdf1a057581af86fa3577748e4d850e52343b2b4c42773610b239
Source0:        https://github.com/codehaus-plexus/plexus-utils/archive/refs/tags/plexus-utils-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
%endif

%description
The Plexus Utils 4 API used by newer Maven plugins.

%prep
%autosetup -n plexus-utils-plexus-utils-%{version}
# Spark Connect and existing plugins resolve older coordinates in this series.
%mvn_compat_version : 4 %{version} 4.0.2 4.0.1

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
