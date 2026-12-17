# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jdeparser
Version:        2.1.0
Release:        %autorelease
Summary:        Java source generator for annotation processors
License:        Apache-2.0
URL:            https://github.com/jdeparser/jdeparser2
VCS:            git:https://github.com/jdeparser/jdeparser2.git
#!RemoteAsset:  sha256:bba28a7b341772d1abbe7654b104f00ef82b22f94f235c2494f9d9c974e2af77
Source0:        https://codeload.github.com/jdeparser/jdeparser2/tar.gz/refs/tags/%{version}#/jdeparser2-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)

%description
JDeparser provides a Java API for constructing expressions, statements
and type declarations and writing them as Java source files.

%prep
%autosetup -n jdeparser2-%{version}

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
