# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           xnio
Version:        3.8.17.Final
Release:        %autorelease
Summary:        Java I/O framework and NIO transport
License:        Apache-2.0
URL:            https://github.com/xnio/xnio
VCS:            git:https://github.com/xnio/xnio.git
#!RemoteAsset:  sha256:f6311bd2761c5c360006dfda0ff7cda0bee3577d898d2a3bee55fc6451e852f9
Source0:        https://codeload.github.com/xnio/xnio/tar.gz/refs/tags/%{version}#/xnio-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.jboss.bridger:bridger)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(org.jboss.threads:jboss-threads)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.wildfly.client:wildfly-client-config)
BuildRequires:  mvn(org.wildfly.common:wildfly-common)

%description
XNIO provides asynchronous channels, network worker threads and utilities
for integrating SASL and TLS with Java I/O. The NIO implementation provides
the default transport.

%prep
%autosetup
%pom_remove_plugin :maven-javadoc-plugin api nio-impl
%pom_remove_plugin :maven-source-plugin nio-impl
# Let both modules inherit the same annotation processor configuration.
%pom_add_plugin :maven-compiler-plugin . '
  <configuration><annotationProcessors>
    <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
  </annotationProcessors></configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
