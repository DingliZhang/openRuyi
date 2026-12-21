# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-uuid-generator
Version:        5.2.0
Release:        %autorelease
Summary:        Java library for generating UUIDs
License:        Apache-2.0
URL:            https://github.com/cowtowncoder/java-uuid-generator
VCS:            git:https://github.com/cowtowncoder/java-uuid-generator.git
#!RemoteAsset:  sha256:d96f42b5e2d69144c3abd37680f00d00d0941757ef2e093c2f0d10bd9b8b9a75
Source0:        https://codeload.github.com/cowtowncoder/java-uuid-generator/tar.gz/refs/tags/java-uuid-generator-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml:oss-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Java UUID Generator creates time-based, name-based and random identifiers
and provides a command line tool for generating them.

%prep
%autosetup -n java-uuid-generator-java-uuid-generator-%{version}
%pom_change_dep log4j:log4j org.apache.logging.log4j:log4j-1.2-api:any:provided
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license src/main/resources/META-INF/LICENSE src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
