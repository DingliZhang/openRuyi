# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           datanucleus-maven-plugin
Version:        6.0.1
Release:        %autorelease
Summary:        Maven plugin for DataNucleus enhancement and schema management
License:        Apache-2.0
URL:            https://www.datanucleus.org/
VCS:            git:https://github.com/datanucleus/datanucleus-maven-plugin.git
#!RemoteAsset:  sha256:f20be00a35d8fc747a8b5581020d9ac13479842f0aa64612cee18a02f77edb11
Source0:        https://codeload.github.com/datanucleus/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.datanucleus:datanucleus-core)
BuildRequires:  mvn(org.datanucleus:datanucleus-maven-parent:pom:)
BuildRequires:  mvn(org.datanucleus:javax.jdo)

%description
The DataNucleus Maven plugin invokes the bytecode enhancer and schema
management tools using the persistence implementation on the project
classpath.

%prep
%autosetup -n %{name}-%{name}-%{version}
# The persistence API and provider are loaded from the consuming project.
%pom_remove_dep :javax.persistence
%pom_remove_dep :jakarta.persistence
%pom_remove_dep :plexus-container-default
%pom_change_dep :datanucleus-core ::any
%pom_change_dep :javax.jdo ::any
%pom_change_dep :maven-artifact :::provided
%pom_change_dep :maven-plugin-api :::provided
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
