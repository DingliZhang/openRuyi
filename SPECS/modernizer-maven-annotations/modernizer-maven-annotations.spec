# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           modernizer-maven-annotations
Version:        1.8.0
Release:        %autorelease
Summary:        Java annotations for suppressing Modernizer diagnostics
License:        Apache-2.0
URL:            https://github.com/gaul/modernizer-maven-plugin
VCS:            git:https://github.com/gaul/modernizer-maven-plugin.git
#!RemoteAsset:  sha256:52638b79e6c3b12ac963a47b63cc09bea8c08fa31c946fc14cb94b4236ea122f
Source0:        https://codeload.github.com/gaul/modernizer-maven-plugin/tar.gz/refs/tags/modernizer-maven-plugin-%{version}#/modernizer-maven-annotations-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -f
BuildOption(build):  modernizer-maven-annotations/pom.xml
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
These annotations mark locations where applications deliberately use
older Java APIs. They can be used independently of the Maven plugin.

%prep
%autosetup -n modernizer-maven-plugin-modernizer-maven-plugin-%{version}

# The annotations have no plugin or policy dependencies of their own.
%pom_remove_parent modernizer-maven-annotations
%pom_xpath_inject pom:project '<groupId>org.gaul</groupId><version>%{version}</version>' modernizer-maven-annotations
%pom_remove_plugin :maven-checkstyle-plugin modernizer-maven-annotations

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
