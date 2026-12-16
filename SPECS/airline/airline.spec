# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           airline
Version:        0.9
Release:        %autorelease
Summary:        Annotation-driven command-line parser for Java
License:        Apache-2.0
URL:            https://github.com/airlift/airline
VCS:            git:https://github.com/airlift/airline.git
#!RemoteAsset:  sha256:203e4220f6f17011414ba45fd15dfc5c05782b1b250ab92ab0603acbce6f0cbc
Source0:        https://codeload.github.com/airlift/airline/tar.gz/refs/tags/%{version}#/airline-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(javax.inject:javax.inject)

%description
Airline derives commands, options, help messages and subcommands
from Java annotations.

%prep
%autosetup -n airline-%{version}

# Airbase supplies the release configuration and managed versions.
%pom_remove_parent
%pom_xpath_inject /pom:project '<groupId>io.airlift</groupId>'
%pom_xpath_inject 'pom:dependencies/pom:dependency[not(pom:version)]' '<version>any</version>'

%files -f .mfiles
%doc README.md
%license license.txt notice.md

%changelog
%autochangelog
