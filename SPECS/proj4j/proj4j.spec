# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           proj4j
Version:        1.2.2
Release:        %autorelease
Summary:        Java cartographic projections and coordinate transformations
License:        Apache-2.0 AND LicenseRef-openRuyi-EPSG
URL:            https://github.com/locationtech/proj4j
VCS:            git:https://github.com/locationtech/proj4j.git
#!RemoteAsset:  sha256:9d2467d097aa0bba3cc578f615841700ad3b35f2c86d01051a65893666f694a8
Source0:        https://codeload.github.com/locationtech/proj4j/tar.gz/refs/tags/v%{version}#/proj4j-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Proj4J transforms coordinates between geographic and projected reference
systems. It includes the EPSG definitions used to look up spatial
reference identifiers.

%prep
%autosetup
# The upstream release POMs already contain the tag version.
rm .mvn/extensions.xml
%pom_xpath_remove "pom:dependency[pom:scope='test']" core
%pom_remove_plugin :maven-source-plugin core epsg
%pom_remove_plugin :maven-javadoc-plugin core epsg
%pom_remove_plugin :maven-surefire-plugin core epsg

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE.EPSG notice.md

%changelog
%autochangelog
