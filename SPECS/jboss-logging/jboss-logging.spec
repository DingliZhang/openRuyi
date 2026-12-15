# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jboss-logging
Version:        3.6.3.Final
Release:        %autorelease
Summary:        JBoss logging facade for Java applications
License:        Apache-2.0
URL:            https://github.com/jboss-logging/jboss-logging
VCS:            git:https://github.com/jboss-logging/jboss-logging.git
#!RemoteAsset:  sha256:3f0b88da0b7f610c7a1fb30991d83513e2f5332d3254b3aac6c3f2712e385666
Source0:        https://codeload.github.com/jboss-logging/jboss-logging/tar.gz/refs/tags/v%{version}#/jboss-logging-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(io.github.dmlloyd.module-info:module-info)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.jboss.logmanager:jboss-logmanager)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
JBoss Logging lets applications use a common logging interface with the
JDK logger, JBoss LogManager, SLF4J, Reload4j or Log4j 2 as the provider.

%prep
%autosetup
# These imports only manage the upstream test suite.
%pom_remove_dep org.junit:junit-bom
%pom_remove_dep org.junit.jupiter:junit-jupiter
%pom_remove_plugin :formatter-maven-plugin
%pom_remove_plugin :impsort-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_change_dep log4j:log4j ch.qos.reload4j:reload4j:any:provided

# The distribution's Log4j 1 provider supplies this JPMS module name.
sed -i 's/module: log4j.api.*/module: ch.qos.reload4j/' src/main/java/module-info.yml

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt

%changelog
%autochangelog
