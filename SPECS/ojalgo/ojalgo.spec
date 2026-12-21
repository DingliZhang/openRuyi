# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ojalgo
Version:        58.2.0
Release:        %autorelease
Summary:        Mathematical optimisation and linear algebra for Java
License:        MIT
URL:            https://github.com/optimatika/ojAlgo
VCS:            git:https://github.com/optimatika/ojAlgo.git
#!RemoteAsset:  sha256:d1a278ab4ca0116278dcd70b582193a29b22cc22dee49e8727af48654ea25449
Source0:        https://codeload.github.com/optimatika/ojAlgo/tar.gz/refs/tags/v%{version}#/ojAlgo-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
ojAlgo implements matrix and vector operations, numerical methods
and linear and integer optimisation in Java. The Hadoop resource
estimator uses its expressions-based model for predicting resource needs.

%prep
%autosetup -n ojAlgo-%{version}
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :central-publishing-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
