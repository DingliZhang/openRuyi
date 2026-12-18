# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           crac
Version:        1.4.0
Release:        %autorelease
Summary:        Java checkpoint and restore API
License:        BSD-2-Clause
URL:            https://github.com/CRaC/org.crac
VCS:            git:https://github.com/CRaC/org.crac.git
#!RemoteAsset:  sha256:e5d64b718a32d582b1fcbcd48741e09051f3a951d8547bb71e90155561949949
Source0:        https://codeload.github.com/CRaC/org.crac/tar.gz/refs/tags/%{version}#/org.crac-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
The org.crac library provides a portable interface to OpenJDK Coordinated
Restore at Checkpoint. Applications can register handlers even on runtimes
without checkpoint support.

%prep
%autosetup -n org.crac-%{version}
# Publishing profiles configure signing and deployment to Maven Central.
%pom_xpath_remove /pom:project/pom:profiles
%pom_remove_plugin :maven-release-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
