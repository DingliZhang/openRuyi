# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-jxpath
Version:        1.4.0
Release:        %autorelease
Summary:        XPath queries for Java object graphs
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-jxpath/
VCS:            git:https://github.com/apache/commons-jxpath.git
#!RemoteAsset:  sha256:12cd27e4fda9c585215bb59cee0505a2236b9b3468623ef88502c7b6bd762f5e
Source0:        https://codeload.github.com/apache/commons-jxpath/tar.gz/refs/tags/rel/commons-jxpath-%{version}#/commons-jxpath-rel-commons-jxpath-%{version}.tar.gz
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
BuildRequires:  mvn(javax.servlet.jsp:javax.servlet.jsp-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.jdom:jdom)

%description
Apache Commons JXPath interprets XPath expressions over JavaBeans,
maps, collections and XML documents.

%prep
%autosetup -n commons-jxpath-rel-commons-jxpath-%{version}
%pom_change_dep javax.servlet:servlet-api javax.servlet:javax.servlet-api:any
%pom_change_dep javax.servlet:jsp-api javax.servlet.jsp:javax.servlet.jsp-api:any

# Exclude site publication metadata and upstream release reports.
%pom_add_plugin :maven-site-plugin . '
  <executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='apache-rat-plugin']" '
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
