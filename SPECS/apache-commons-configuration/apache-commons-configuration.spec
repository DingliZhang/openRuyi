# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-configuration
Version:        2.15.1
Release:        %autorelease
Summary:        Configuration management for Java applications
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-configuration/
VCS:            git:https://github.com/apache/commons-configuration.git
#!RemoteAsset:  sha256:17ddbb7a0358487200e36a7d1c2fd58a5c1355510d0baf7ec4677ce45b21f1c1
Source0:        https://codeload.github.com/apache/commons-configuration/tar.gz/refs/tags/rel/commons-configuration-%{version}#/commons-configuration-rel-commons-configuration-%{version}.tar.gz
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
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-jxpath:commons-jxpath)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.commons:commons-jexl3)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:javacc-maven-plugin)
BuildRequires:  mvn(org.yaml:snakeyaml)
BuildRequires:  mvn(xml-resolver:xml-resolver)

%description
Apache Commons Configuration reads settings from properties, XML, JSON,
YAML and servlet environments. It supports hierarchical configuration,
interpolation, reloading and XPath queries.

%prep
%autosetup -n commons-configuration-rel-commons-configuration-%{version}
%pom_remove_plugin :maven-checkstyle-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"
%pom_remove_dep :log4j-1.2-api
%pom_remove_dep :log4j-core
%pom_change_dep javax.servlet:servlet-api javax.servlet:javax.servlet-api:any

# Use the same expression engine as Hive. Only the private lookup
# implementation refers to JEXL types.
%pom_change_dep :commons-jexl org.apache.commons:commons-jexl3:any
sed -i 's/org.apache.commons.jexl2/org.apache.commons.jexl3/g' pom.xml
sed -i -e 's/org.apache.commons.jexl2/org.apache.commons.jexl3/g' \
    -e 's/\.jexl3.Expression;/.jexl3.JexlExpression;/' \
    -e 's/final Expression exp/final JexlExpression exp/' \
    -e 's/new JexlEngine()/new org.apache.commons.jexl3.JexlBuilder().create()/' \
    src/main/java/org/apache/commons/configuration2/interpol/ExprLookup.java

# Spring and Commons VFS are optional adapters. httpcore-nio is a
# workaround for Moditect and is not referenced by the library.
%pom_remove_dep org.springframework:spring-core
%pom_remove_dep org.springframework:spring-beans
%pom_remove_dep :commons-vfs2
%pom_remove_dep :httpcore-nio
rm -r src/main/java/org/apache/commons/configuration2/spring
rm src/main/java/org/apache/commons/configuration2/io/VFSFileSystem.java \
   src/main/java/org/apache/commons/configuration2/reloading/VFSFileHandlerReloadingDetector.java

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
