# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           classmate
Version:        1.7.1
Release:        %autorelease
Summary:        Java type resolution library
License:        Apache-2.0
URL:            https://github.com/FasterXML/java-classmate
VCS:            git:https://github.com/FasterXML/java-classmate.git
#!RemoteAsset:  sha256:2306a7a53449fd122d8a3262e2c154983475276c517fe53f973349c187da01fb
Source0:        https://codeload.github.com/FasterXML/java-classmate/tar.gz/refs/tags/classmate-%{version}#/classmate-%{version}.tar.gz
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
BuildRequires:  mvn(com.fasterxml:oss-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
ClassMate inspects generic types, inheritance and class members at
runtime. It resolves type parameters for Java frameworks.

%prep
%autosetup -n java-classmate-classmate-%{version}

%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :moditect-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
