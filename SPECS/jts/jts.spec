# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jts
Version:        1.20.0
Release:        %autorelease
Summary:        JTS Topology Suite geometry and I/O libraries
License:        (EPL-2.0 OR BSD-3-Clause) AND BSD-3-Clause
URL:            https://locationtech.github.io/jts/
VCS:            git:https://github.com/locationtech/jts.git
#!RemoteAsset:  sha256:a0ac54c756683035ded0a5211fb9794354e0523601db9839394ae87cf8695270
Source0:        https://codeload.github.com/locationtech/jts/tar.gz/refs/tags/%{version}#/jts-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :jts-io-common
BuildOption(build):  -am

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.googlecode.json-simple:json-simple)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
The JTS core library models planar geometries and implements spatial
predicates, topological operations, spatial indexes and transformations.
The common I/O module adds readers and writers for GeoJSON and other formats.

%prep
%autosetup
# The IO test fixtures and Commons CSV are not used by the format readers.
%pom_xpath_remove "pom:dependency[pom:scope='test']" modules/io/common
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin

%files -f .mfiles
%doc README.md
%license LICENSES.md LICENSE_EDLv1.txt LICENSE_EPLv2.txt OSGEO_LICENSE.txt

%changelog
%autochangelog
