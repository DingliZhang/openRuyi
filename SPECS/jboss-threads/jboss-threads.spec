# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jboss-threads
Version:        2.3.6.Final
Release:        %autorelease
Summary:        Thread pools and concurrency utilities for JBoss
License:        Apache-2.0
URL:            https://github.com/jboss/jboss-threads
VCS:            git:https://github.com/jboss/jboss-threads.git
#!RemoteAsset:  sha256:88437d8fb151543b29be0a49017e9d6a6aad87d2683ad01798461dc88e498dfa
Source0:        https://codeload.github.com/jboss/jboss-threads/tar.gz/refs/tags/%{version}#/jboss-threads-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)
BuildRequires:  mvn(org.jboss:jdk-misc)
BuildRequires:  mvn(org.wildfly.common:wildfly-common)

%description
JBoss Threads provides executor services, thread factories and utilities
for managing threads and scheduling tasks in Java applications.

%prep
%autosetup
%pom_remove_plugin :maven-source-plugin
# The Java 8 implementation uses sun.misc.Unsafe.
%pom_add_dep org.jboss:jdk-misc:any:provided
# Enable the JBoss message bundle generator explicitly on new JDKs.
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']" '
  <configuration><annotationProcessors>
    <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
  </annotationProcessors></configuration>'

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
