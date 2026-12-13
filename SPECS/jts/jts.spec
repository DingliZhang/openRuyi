# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jts
Version:        1.20.0
Release:        %autorelease
Summary:        JTS Topology Suite geometry library
License:        (EPL-2.0 OR BSD-3-Clause) AND BSD-3-Clause
URL:            https://locationtech.github.io/jts/
VCS:            git:https://github.com/locationtech/jts.git
#!RemoteAsset:  sha256:a0ac54c756683035ded0a5211fb9794354e0523601db9839394ae87cf8695270
Source0:        https://codeload.github.com/locationtech/jts/tar.gz/refs/tags/%{version}#/jts-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -pl :jts-core -am

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
The JTS core library models planar geometries and implements spatial
predicates, topological operations, spatial indexes and transformations.

%package tests
Summary:        Test support for the JTS core geometry library
Requires:       %{name} = %{version}-%{release}

%description tests
The upstream core test classes include the fixtures used by JTS IO.

%prep
%autosetup
# Core provides the geometry API for H2. The separate IO module uses
# Commons CSV in its tests, and Commons CSV tests require H2.
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin

%mvn_package :jts-core:jar:tests: tests

%files -f .mfiles
%doc README.md
%license LICENSES.md LICENSE_EDLv1.txt LICENSE_EPLv2.txt OSGEO_LICENSE.txt

%files tests -f .mfiles-tests
%license LICENSES.md LICENSE_EDLv1.txt LICENSE_EPLv2.txt OSGEO_LICENSE.txt

%changelog
%autochangelog
