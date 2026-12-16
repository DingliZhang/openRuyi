# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           everit-json-schema
Version:        1.14.2
Release:        %autorelease
Summary:        JSON Schema validator for Java
License:        Apache-2.0
URL:            https://github.com/everit-org/json-schema
VCS:            git:https://github.com/everit-org/json-schema.git
#!RemoteAsset:  sha256:840362765786b8c1d61905a1c9eda03689205487f5983fc99266a4e222a6155e
Source0:        https://codeload.github.com/everit-org/json-schema/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  core/pom.xml
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.damnhandy:handy-uri-templates)
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(commons-validator:commons-validator)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.json:json)

%description
Everit validates JSON documents using JSON Schema definitions and provides
builders for constructing schema objects in Java.

%prep
%autosetup -n json-schema-%{version}
# Use the Maven Central coordinates from the upstream release process.
%pom_xpath_set /pom:project/pom:groupId com.github.erosb core
%pom_xpath_set /pom:project/pom:artifactId everit-json-schema core
%pom_remove_plugin :jacoco-maven-plugin core
%pom_remove_plugin :coveralls-maven-plugin core
%pom_remove_plugin :spotbugs-maven-plugin core
%pom_remove_plugin :pitest-maven core
%pom_remove_plugin :japicmp-maven-plugin core
%pom_remove_plugin :nexus-staging-maven-plugin core
%pom_remove_plugin :maven-source-plugin core
%pom_remove_plugin :maven-javadoc-plugin core

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
