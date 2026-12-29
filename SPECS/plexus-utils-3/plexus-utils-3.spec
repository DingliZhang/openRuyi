# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven plugins require this API before maven-local is available.
%bcond bootstrap 1

Name:           plexus-utils-3
Version:        3.7.0
Release:        %autorelease
Summary:        Utility classes for Plexus
License:        Apache-1.1 AND Apache-2.0 AND xpp AND BSD-3-Clause AND LicenseRef-openRuyi-Public-Domain
URL:            https://codehaus-plexus.github.io/plexus-utils/
VCS:            git:https://github.com/codehaus-plexus/plexus-utils.git
#!RemoteAsset:  sha256:4303eb9fbbea47d72b64c3e5048bc728142e4db23c0b23218edc7dfd84c547e8
Source0:        https://github.com/codehaus-plexus/plexus-utils/archive/refs/tags/plexus-utils-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
%endif

%description
Plexus utilities for strings, files, streams, and XML.

%prep
%autosetup -n plexus-utils-plexus-utils-%{version}
%pom_remove_dep org.openjdk.jmh:jmh-core
%pom_remove_dep org.openjdk.jmh:jmh-generator-annprocess
%mvn_alias : plexus:plexus-utils

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
