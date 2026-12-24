# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           proj4j
Version:        1.5.0
Release:        %autorelease
Summary:        Java cartographic projections and coordinate transformations
License:        Apache-2.0 AND LicenseRef-openRuyi-EPSG
URL:            https://github.com/locationtech/proj4j
VCS:            git:https://github.com/locationtech/proj4j.git
#!RemoteAsset:  sha256:bee0b16587193af653c954e52f7c9dce650dc9e9e5813decb7ef9a31afcabd10
Source0:        https://codeload.github.com/locationtech/proj4j/tar.gz/refs/tags/v%{version}#/proj4j-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.opengis:geoapi)

%description
Proj4J transforms coordinates between geographic and projected reference
systems. It includes the EPSG definitions used to look up spatial
reference identifiers.

%prep
%autosetup
# The v1.5.0 source tag retains the development version in all four POMs.
rm .mvn/extensions.xml
%pom_xpath_set /pom:project/pom:version %{version}
%pom_xpath_set /pom:project/pom:parent/pom:version %{version} core epsg geoapi
%pom_xpath_remove "pom:dependency[pom:scope='test']" core geoapi
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin . geoapi
%pom_remove_plugin :maven-surefire-plugin

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE.EPSG NOTICE.md

%changelog
%autochangelog
