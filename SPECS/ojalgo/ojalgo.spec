# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ojalgo
Version:        43.0
Release:        %autorelease
Summary:        Mathematical optimisation and linear algebra for Java
License:        MIT
URL:            https://github.com/optimatika/ojAlgo
VCS:            git:https://github.com/optimatika/ojAlgo.git
#!RemoteAsset:  sha256:c92b8723f6f900d835562cef0cb4872fc4ab6807125cedb74a9c520a5cd92958
Source0:        https://codeload.github.com/optimatika/ojAlgo/tar.gz/refs/tags/v43#/ojAlgo-v43.tar.gz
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
%autosetup -n ojAlgo-43
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :nexus-staging-maven-plugin

%files -f .mfiles
%doc README.md
%license license.txt

%changelog
%autochangelog
