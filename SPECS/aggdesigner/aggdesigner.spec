# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aggdesigner
Version:        6.0
Release:        %autorelease
Summary:        Aggregate selection algorithms for analytical queries
License:        Apache-2.0
URL:            https://github.com/julianhyde/aggdesigner
VCS:            git:https://github.com/julianhyde/aggdesigner.git
#!RemoteAsset:  sha256:d883eae8628ab3c9b8f7714ef3c6c8fcae7f5516f2a4ed6296bd8a95b59874dc
Source0:        https://codeload.github.com/julianhyde/aggdesigner/tar.gz/refs/tags/aggdesigner-%{version}#/aggdesigner-aggdesigner-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(commons-logging:commons-logging)

%description
Aggregate Designer selects aggregate tables for a multidimensional schema.
Its algorithm library includes the Monte Carlo algorithm used by Calcite.

%prep
%autosetup -n %{name}-%{name}-%{version}
# Calcite supplies its own schema model and uses the stand-alone algorithms.
%pom_disable_module pentaho-aggdesigner-core
%pom_xpath_remove "pom:dependency[pom:scope='test']" pentaho-aggdesigner-algorithm
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :properties-maven-plugin
%pom_remove_plugin :maven-surefire-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"
%pom_remove_plugin :maven-compiler-plugin

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
