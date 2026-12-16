# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 1.13-1

Name:           automaton
Version:        1.13.1
Release:        %autorelease
Summary:        Finite-state automata and regular expressions for Java
License:        BSD-3-Clause
URL:            https://www.brics.dk/automaton/
VCS:            git:https://github.com/cs-au-dk/dk.brics.automaton.git
#!RemoteAsset:  sha256:8c5b650a8a0d9e9f1054aa810bc472df2aacb18d4de6d716bd9f7516876b248a
Source0:        https://codeload.github.com/cs-au-dk/dk.brics.automaton/tar.gz/refs/tags/v%{upstream_version}#/automaton-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)

%description
The dk.brics.automaton library implements deterministic and
nondeterministic finite automata over the Unicode character set.

%prep
%autosetup -n dk.brics.automaton-%{upstream_version}

%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license COPYING

%changelog
%autochangelog
