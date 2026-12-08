# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1

Name:           plexus-classworlds
Version:        2.8.0
Release:        %autorelease
Summary:        Class loader management for Plexus
License:        Apache-2.0 AND Plexus
URL:            https://github.com/codehaus-plexus/plexus-classworlds
#!RemoteAsset:  sha256:6c85f80a054e91b4bc59fc6fc7e26f95645699ecef913ec3489a260a8e82324a
Source0:        https://github.com/codehaus-plexus/plexus-classworlds/archive/refs/tags/plexus-classworlds-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
%endif

%description
Class loader management for Plexus.

%prep
%autosetup -n plexus-classworlds-plexus-classworlds-%{version} -p1

%mvn_alias : classworlds:classworlds
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_xpath_inject pom:properties '<argLine/>'

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE-Codehaus.txt LICENSE.txt

%changelog
%autochangelog
