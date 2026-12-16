# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jboss-modules
Version:        2.3.0
Release:        %autorelease
Summary:        Modular class loading and execution environment for Java
License:        Apache-2.0
URL:            https://github.com/jboss-modules/jboss-modules
VCS:            git:https://github.com/jboss-modules/jboss-modules.git
#!RemoteAsset:  sha256:088ea126c3963853ef70355e8efeecc89e21d7d1d8fc9bf6e3cc046e40a77ef7
Source0:        https://codeload.github.com/jboss-modules/jboss-modules/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jboss.bridger:bridger)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)

%description
JBoss Modules implements a modular class loader and launcher for Java
applications, with explicit dependencies and isolated class paths.

%prep
%autosetup
%pom_remove_plugin :jacoco-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
