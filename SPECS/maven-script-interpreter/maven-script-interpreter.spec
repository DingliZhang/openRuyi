# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-script-interpreter
Version:        1.2
Release:        %autorelease
Summary:        Script execution support for Maven plugins
License:        Apache-2.0
URL:            https://github.com/apache/maven-script-interpreter
VCS:            git:https://github.com/apache/maven-script-interpreter.git
#!RemoteAsset:  sha256:69235cd9efbff548e46658f837fa72ece57843f2c8f7bfdab6b0348256ce7c80
Source0:        https://codeload.github.com/apache/maven-script-interpreter/tar.gz/refs/tags/maven-script-interpreter-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.beanshell:bsh)
BuildRequires:  mvn(org.codehaus.groovy:groovy-all)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)

%description
The Maven Script Interpreter runs Groovy, BeanShell and Ant scripts
with project variables and a shared output stream.

%prep
%autosetup -n %{name}-%{name}-%{version}
install -pm 0644 %{SOURCE1} LICENSE
# The distribution builds the complete Groovy 2 API in groovy-all.
%pom_change_dep org.codehaus.groovy:groovy :groovy-all

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
