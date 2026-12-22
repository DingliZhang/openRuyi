# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-jexl
Version:        3.7.1
Release:        %autorelease
Summary:        Apache Commons Java expression language
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-jexl/
VCS:            git:https://github.com/apache/commons-jexl.git
#!RemoteAsset:  sha256:986b8a0301d0133f00ad1ec19015226c96eb9f1ab3d25d91d82623fa079640fd
Source0:        https://codeload.github.com/apache/commons-jexl/tar.gz/refs/tags/rel/commons-jexl-%{version}#/commons-jexl-rel-commons-jexl-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Pmodule-name,!jacoco
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -DbuildNumber.skip=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:javacc-maven-plugin)

%description
Apache Commons JEXL evaluates expressions and scripts in Java applications.

%prep
%autosetup -n commons-jexl-rel-commons-jexl-%{version}

# Run JJTree and JavaCC on the upstream parser grammar.
%pom_xpath_set "pom:plugin[pom:artifactId='ph-javacc-maven-plugin']/pom:groupId" org.codehaus.mojo
%pom_xpath_set "pom:plugin/pom:artifactId[.='ph-javacc-maven-plugin']" javacc-maven-plugin
# The system JavaCC already declares the lookahead sentinel static.
%pom_remove_plugin :maven-antrun-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin

# Exclude site publication metadata and upstream release reports.
%pom_add_plugin :maven-site-plugin . '
  <executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.apache.rat:apache-rat-plugin . '
  <executions><execution><id>rat-check</id><phase>none</phase></execution></executions>'

%pom_add_plugin org.cyclonedx:cyclonedx-maven-plugin . '
  <executions><execution><id>build-sbom-cyclonedx</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.spdx:spdx-maven-plugin . '
  <executions><execution><id>build-sbom-spdx</id><phase>none</phase></execution></executions>'

# Use the automatic module name from the Commons parent.
%pom_add_plugin org.moditect:moditect-maven-plugin . '
  <executions><execution><id>add-module-infos</id><phase>none</phase></execution></executions>'

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
