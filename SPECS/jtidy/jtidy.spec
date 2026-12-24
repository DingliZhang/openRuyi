# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jtidy
Version:        1.0.5
Release:        %autorelease
Summary:        Java HTML parser, syntax checker and pretty printer
License:        HTMLTIDY
URL:            https://github.com/jtidy/jtidy
VCS:            git:https://github.com/jtidy/jtidy.git
#!RemoteAsset:  sha256:6a7447f1f91fe5e27bc3e1cbd2c86fb06d6a4762202e43275bd74292de865edb
Source0:        https://codeload.github.com/jtidy/jtidy/tar.gz/refs/tags/jtidy-%{version}#/jtidy-jtidy-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
JTidy is a Java port of HTML Tidy. It checks, repairs and reformats HTML,
exposes the resulting document through DOM and includes an Ant task.

%prep
%autosetup -n jtidy-jtidy-%{version}
# Tests log through the SLF4J API without using any Log4j classes.
%pom_change_dep org.slf4j:slf4j-log4j12 org.slf4j:slf4j-simple:any:test
%pom_change_dep org.apache.logging.log4j:log4j-core org.slf4j:slf4j-api:any:test

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
