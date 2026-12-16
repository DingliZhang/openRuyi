# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jdbi
Version:        2.78
Release:        %autorelease
Summary:        SQL convenience and object mapping API for JDBC
License:        Apache-2.0
URL:            https://github.com/jdbi/jdbi
VCS:            git:https://github.com/jdbi/jdbi.git
#!RemoteAsset:  sha256:fab22d1414e8e3f32d5b1788099ba13f78e619c3c39739194aada94ca402c7b4
Source0:        https://codeload.github.com/jdbi/jdbi/tar.gz/refs/tags/jdbi-%{version}#/jdbi-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(cglib:cglib)
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.fasterxml:classmate)
BuildRequires:  mvn(com.google.code.findbugs:findbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(org.antlr:antlr-runtime)
BuildRequires:  mvn(org.antlr:antlr3-maven-plugin)
BuildRequires:  mvn(org.antlr:stringtemplate)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.springframework:spring-beans)
BuildRequires:  mvn(org.springframework:spring-jdbc)
BuildRequires:  mvn(org.springframework:spring-tx)

%description
JDBI adds named parameters, result mappers and declarative SQL object
interfaces to JDBC. This package supports the v2 API used by Druid.

%prep
%autosetup -n jdbi-jdbi-%{version}

%pom_remove_parent
%pom_remove_plugin :maven-toolchains-plugin
# Keep the generated parser linked to the distribution ANTLR runtime.
%pom_remove_plugin :maven-shade-plugin
%pom_change_dep log4j:log4j ch.qos.reload4j:reload4j
%pom_add_dep com.google.code.findbugs:jsr305:any:provided
%pom_change_dep com.google.code.findbugs:annotations :findbugs-annotations

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
