# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           apache-commons-validator
Version:        1.11.0
Release:        %autorelease
Summary:        Data validation framework and reusable Java validators
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-validator/
VCS:            git:https://github.com/apache/commons-validator.git
#!RemoteAsset:  sha256:07e4611afbba94b71fcc7ab4c41d8f541de876fc541edd5900bdca211af4b44e
Source0:        https://codeload.github.com/apache/commons-validator/tar.gz/refs/tags/rel/commons-validator-%{version}#/commons-validator-%{version}.tar.gz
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
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-digester:commons-digester)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Apache Commons Validator provides reusable routines for validating dates,
numbers, email addresses and URLs. Its validation framework can also
apply rules declared in XML to JavaBeans.

%prep
%autosetup -n commons-validator-rel-commons-validator-%{version}
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']"

# Skip inherited Javadoc resources and source and test classifiers.
%pom_add_plugin :maven-antrun-plugin . '
  <executions><execution><id>javadoc.resources</id><phase>none</phase></execution></executions>'
%pom_add_plugin :maven-source-plugin . '
  <executions><execution><id>create-source-jar</id><phase>none</phase></execution></executions>'
%pom_add_plugin :maven-jar-plugin . '
  <executions><execution><id>default</id><phase>none</phase></execution></executions>'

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
