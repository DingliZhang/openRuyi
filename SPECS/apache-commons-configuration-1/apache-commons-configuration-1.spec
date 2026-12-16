# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-configuration-1
Version:        1.10
Release:        %autorelease
Summary:        Configuration management for the original Commons Configuration API
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-configuration/
VCS:            git:https://github.com/apache/commons-configuration.git
#!RemoteAsset:  sha256:01168ad9e16e2c168dfe1e20a8af1dd312707edf9631de68eb8a909fd5e3fb7b
Source0:        https://codeload.github.com/apache/commons-configuration/tar.gz/refs/tags/CONFIGURATION_1_10#/commons-configuration-%{version}.tar.gz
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
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-digester:commons-digester)
BuildRequires:  mvn(commons-jxpath:commons-jxpath)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.commons:commons-jexl3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.commons:commons-vfs2)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:javacc-maven-plugin)
BuildRequires:  mvn(xml-resolver:xml-resolver)

%description
Apache Commons Configuration 1 reads Java properties, XML and property
lists through the org.apache.commons.configuration interfaces. These
interfaces are used by Atlas and the Hive replication client.

%prep
%autosetup -n commons-configuration-CONFIGURATION_1_10
%pom_xpath_set pom:properties/pom:maven.compiler.source 8
%pom_xpath_set pom:properties/pom:maven.compiler.target 8
%pom_xpath_inject pom:project/pom:properties '<commons.module.name>org.apache.commons.configuration</commons.module.name>'
%pom_change_dep javax.servlet:servlet-api javax.servlet:javax.servlet-api:any:provided
%pom_remove_dep :xml-apis
%pom_remove_dep log4j:log4j
%pom_remove_plugin :maven-source-plugin

# ConfigurationConverter exposes ExtendedProperties in its public API.
%pom_xpath_remove "pom:dependency[pom:artifactId='commons-collections']/pom:optional"

# Only the private expression evaluator uses the old JEXL API.
%pom_change_dep :commons-jexl org.apache.commons:commons-jexl3:any
sed -i 's/org.apache.commons.jexl2/org.apache.commons.jexl3/g' pom.xml
sed -i -e 's/org.apache.commons.jexl2/org.apache.commons.jexl3/g' \
    -e 's/\.jexl3.Expression;/.jexl3.JexlExpression;/' \
    -e 's/Expression exp =/JexlExpression exp =/' \
    -e 's/new JexlEngine()/new org.apache.commons.jexl3.JexlBuilder().create()/' \
    src/main/java/org/apache/commons/configuration/interpol/ExprLookup.java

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
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
