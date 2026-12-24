# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           r2dbc-spi
Version:        1.0.0.RELEASE
Release:        %autorelease
Summary:        Reactive Relational Database Connectivity service provider interface
License:        Apache-2.0
URL:            https://github.com/r2dbc/r2dbc-spi
VCS:            git:https://github.com/r2dbc/r2dbc-spi.git
#!RemoteAsset:  sha256:4eb318e7a64dbda62f7578695253b58cd3823669a0d5b2f89d01ce79e39306ff
Source0:        https://codeload.github.com/r2dbc/r2dbc-spi/tar.gz/refs/tags/v%{version}#/r2dbc-spi-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)

%description
R2DBC defines non-blocking database access contracts based on Reactive
Streams. Driver implementations supply connections, statements and results
through this interface.

%prep
%autosetup -n r2dbc-spi-%{version}
# The other modules implement the TCK and the specification document.
cp -p r2dbc-spi/pom.xml .
mv r2dbc-spi/src .
%pom_xpath_remove '/pom:project/pom:parent|/pom:project/pom:build|pom:dependency[pom:scope="test"]'
%pom_xpath_inject pom:project '<groupId>io.r2dbc</groupId><version>%{version}</version>'
%pom_change_dep org.reactivestreams:reactive-streams ::any
%pom_change_dep com.google.code.findbugs:jsr305 ::any

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
