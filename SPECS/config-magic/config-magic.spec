# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           config-magic
Version:        0.22
Release:        %autorelease
Summary:        Annotation-based Java configuration library
License:        Apache-2.0
URL:            https://github.com/brianm/config-magic
VCS:            git:https://github.com/brianm/config-magic.git
#!RemoteAsset:  sha256:d2a597d7276cb376240d0057200be4fce5c14c30a5b3c7e615860b7710cd5c79
Source0:        https://codeload.github.com/brianm/config-magic/tar.gz/refs/tags/config-magic-%{version}#/config-magic-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(cglib:cglib)
BuildRequires:  mvn(commons-configuration:commons-configuration)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
Config Magic maps Java properties to annotated interfaces and classes
and supplies configuration factories for Java applications.

%prep
%autosetup -n config-magic-config-magic-%{version}

# Use the system CGLIB and servlet implementation.
%pom_change_dep cglib:cglib-nodep cglib:cglib
%pom_change_dep javax.servlet:servlet-api javax.servlet:javax.servlet-api
%pom_remove_plugin :maven-shade-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-compiler-plugin

%files -f .mfiles
%doc README.md

%changelog
%autochangelog
