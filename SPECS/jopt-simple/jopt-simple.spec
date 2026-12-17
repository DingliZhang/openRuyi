# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jopt-simple
Version:        5.0.4
Release:        %autorelease
Summary:        Command-line option parser for Java
License:        MIT
URL:            https://jopt-simple.github.io/jopt-simple/
VCS:            git:https://github.com/jopt-simple/jopt-simple.git
#!RemoteAsset:  sha256:efb97daa0086a8c0d44877e9247a57cce3342dc5c1ed0f7ab0cf5e1a2b4b6a5b
Source0:        https://codeload.github.com/jopt-simple/jopt-simple/tar.gz/refs/tags/jopt-simple-%{version}#/jopt-simple-jopt-simple-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
JOpt Simple parses command-line options and arguments in Java programs.
It supports short and long options and automatic help formatting.

%prep
%autosetup -n jopt-simple-jopt-simple-%{version}
%pom_remove_parent
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :pitest-maven
%pom_remove_plugin :cobertura-maven-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-antrun-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
