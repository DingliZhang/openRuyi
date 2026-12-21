# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-build-helper-plugin
Version:        3.9.0
Release:        %autorelease
Summary:        Maven plugin for additional build inputs and properties
License:        MIT
URL:            https://www.mojohaus.org/build-helper-maven-plugin/
VCS:            git:https://github.com/mojohaus/build-helper-maven-plugin.git
#!RemoteAsset:  sha256:c9e9f8a1cf2424ecec8934264536b333dc84b807f454cee22916982aaa878899
Source0:        https://codeload.github.com/mojohaus/build-helper-maven-plugin/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache-extras.beanshell:bsh)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:file-management)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.mojo:mojo-parent:pom:)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The Build Helper Maven plugin adds source and resource roots, attaches
artifacts, and computes properties used during the Maven build.

%prep
%autosetup -n build-helper-maven-plugin-%{version}
%pom_remove_plugin :maven-checkstyle-plugin
# Keep the parent release checks and formatter out of the packaging build.
%pom_add_plugin :maven-enforcer-plugin . '
  <executions><execution><id>mojo-enforcer-rules</id><phase>none</phase></execution></executions>'
%pom_add_plugin com.diffplug.spotless:spotless-maven-plugin . '
  <executions><execution><id>spotless-check</id><phase>none</phase></execution></executions>'

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
