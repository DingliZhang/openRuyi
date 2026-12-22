# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-dbcp
Version:        2.14.0
Release:        %autorelease
Summary:        Apache Commons database connection pooling library
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-dbcp/
VCS:            git:https://github.com/apache/commons-dbcp.git
#!RemoteAsset:  sha256:cbbb31c5c556ee8383b08da5330e10e051dd95ab0b30fad18d2470f4a580dfb6
Source0:        https://archive.apache.org/dist/commons/dbcp/source/commons-dbcp2-%{version}-src.tar.gz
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
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.commons:commons-pool2)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Apache Commons DBCP provides JDBC connection pools, pooled data sources
and support for connections managed by a JTA transaction manager.

%prep
%autosetup -n commons-dbcp2-%{version}-src
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_remove_plugin :japicmp-maven-plugin

# The Commons parent also attaches Javadoc resources and source archives.
%pom_add_plugin :maven-antrun-plugin . '
  <executions><execution><id>javadoc.resources</id><phase>none</phase></execution></executions>'
%pom_add_plugin :maven-source-plugin . '
  <executions><execution><id>create-source-jar</id><phase>none</phase></execution></executions>'

# Exclude site publication metadata and upstream release reports.
%pom_add_plugin :maven-site-plugin . '
  <executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.apache.rat:apache-rat-plugin . '
  <executions><execution><id>rat-check</id><phase>none</phase></execution></executions>'

%pom_add_plugin org.cyclonedx:cyclonedx-maven-plugin . '
  <executions><execution><id>build-sbom-cyclonedx</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.spdx:spdx-maven-plugin . '
  <executions><execution><id>build-sbom-spdx</id><phase>none</phase></execution></executions>'

# The module-name profile supplies the automatic module name.
%pom_add_plugin org.moditect:moditect-maven-plugin . '
  <executions><execution><id>add-module-infos</id><phase>none</phase></execution></executions>'

%files -f .mfiles
%doc README.md RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
