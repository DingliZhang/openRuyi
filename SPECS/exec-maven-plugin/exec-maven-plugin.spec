# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           exec-maven-plugin
Version:        3.8.0
Release:        %autorelease
Summary:        Maven plugin for running external and Java programs
License:        Apache-2.0
URL:            https://www.mojohaus.org/exec-maven-plugin/
VCS:            git:https://github.com/mojohaus/exec-maven-plugin.git
#!RemoteAsset:  sha256:1f8255f0a537c62614629b9cb95ac9f81b3860a09e9439b140f2d397fd207897
Source0:        https://codeload.github.com/mojohaus/exec-maven-plugin/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.commons:commons-exec)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.mojo:mojo-parent:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils:4.3.0)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The Exec Maven plugin runs either a system command or a Java class as part of
a Maven build.

%prep
%autosetup
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :maven-dependency-plugin
%pom_change_dep :plexus-utils org.codehaus.plexus:plexus-utils:4.3.0

# Disable the parent POM release policy and source formatter.
%pom_add_plugin org.apache.maven.plugins:maven-enforcer-plugin . \
    '<executions><execution><id>mojo-enforcer-rules</id><phase>none</phase></execution></executions>'
%pom_add_plugin com.diffplug.spotless:spotless-maven-plugin . \
    '<executions><execution><id>spotless-check</id><phase>none</phase></execution></executions>'

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
