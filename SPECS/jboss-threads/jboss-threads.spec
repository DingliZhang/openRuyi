# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jboss-threads
Version:        3.12.0
Release:        %autorelease
Summary:        Thread pools and concurrency utilities for JBoss
License:        Apache-2.0
URL:            https://github.com/jboss/jboss-threads
VCS:            git:https://github.com/jboss/jboss-threads.git
#!RemoteAsset:  sha256:0c8c536006de5693b53e7ffb6cf2ed5d1306daba997fc377d9c37954057c99bc
Source0:        https://codeload.github.com/jboss/jboss-threads/tar.gz/refs/tags/%{version}#/jboss-threads-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-annotation)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-constraint)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-cpu)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-function)
BuildRequires:  mvn(org.graalvm.sdk:nativeimage)
BuildRequires:  mvn(org.wildfly.common:wildfly-common)

%description
JBoss Threads provides executor services, thread factories and utilities
for managing threads and scheduling tasks in Java applications.

%prep
%autosetup
%pom_remove_plugin :maven-source-plugin
# Use the packaged processor on the compile class path.
%pom_xpath_remove pom:annotationProcessorPaths
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" '
  <annotationProcessors>
    <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
  </annotationProcessors>'
%pom_add_dep org.jboss.logging:jboss-logging-processor:any:provided

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
