# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1

Name:           plexus-classworlds
Version:        2.12.3
Release:        %autorelease
Summary:        Class loader management for Plexus
License:        Apache-2.0 AND Plexus
URL:            https://github.com/codehaus-plexus/plexus-classworlds
#!RemoteAsset:  sha256:0487c212f46e665b472c1cce4c0a0d6985ed818e5781cea7f261616d6dd5c3de
Source0:        https://github.com/codehaus-plexus/plexus-classworlds/archive/refs/tags/plexus-classworlds-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
%endif

%description
Class loader management for Plexus.

%prep
%autosetup -n plexus-classworlds-plexus-classworlds-%{version}

%mvn_alias : classworlds:classworlds
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :jacoco-maven-plugin

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license LICENSE-Codehaus.txt LICENSE.txt

%changelog
%autochangelog
