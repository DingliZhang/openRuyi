# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           wildfly-client-config
Version:        1.0.1.Final
Release:        %autorelease
Summary:        XML configuration reader for WildFly clients
License:        Apache-2.0
URL:            https://github.com/wildfly/wildfly-client-config
VCS:            git:https://github.com/wildfly/wildfly-client-config.git
#!RemoteAsset:  sha256:94e967d52c3dcd18957e60eb56502ee8a63d3964467b56ad4bf98bf9ee788068
Source0:        https://codeload.github.com/wildfly/wildfly-client-config/tar.gz/refs/tags/%{version}#/wildfly-client-config-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)
BuildRequires:  mvn(org.wildfly.common:wildfly-common)

%description
WildFly Client Configuration locates and parses XML configuration files
for WildFly client libraries, including XML inclusion and expressions.

%prep
%autosetup
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-javadoc-plugin
# Enable the JBoss message bundle generator explicitly on new JDKs.
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']" '
  <configuration><annotationProcessors>
    <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
  </annotationProcessors></configuration>'

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
