# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-script-interpreter
Version:        1.10
Release:        %autorelease
Summary:        Script execution support for Maven plugins
License:        Apache-2.0
URL:            https://github.com/apache/maven-script-interpreter
VCS:            git:https://github.com/apache/maven-script-interpreter.git
#!RemoteAsset:  sha256:9254528cb83fc4f7660a198904df1f765089f770a984a4f5cf14d3e7a5d75191
Source0:        https://codeload.github.com/apache/maven-script-interpreter/tar.gz/refs/tags/maven-script-interpreter-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(io.github.beanshell:bsh)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:50)
BuildRequires:  mvn(org.codehaus.groovy:groovy-all)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The Maven Script Interpreter runs Groovy and BeanShell scripts with
project variables and a shared output stream.

%prep
%autosetup -n %{name}-%{name}-%{version}
# The dependency plugin only copies the WireMock fixture for the tests.
%pom_remove_plugin :maven-dependency-plugin
%pom_change_dep org.apache.groovy:groovy org.codehaus.groovy:groovy-all:any
%pom_change_dep org.apache-extras.beanshell:bsh io.github.beanshell:bsh:any

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
