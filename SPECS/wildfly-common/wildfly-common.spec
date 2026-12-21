# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           wildfly-common
Version:        2.0.1
Release:        %autorelease
Summary:        Common utility classes for WildFly
License:        Apache-2.0
URL:            https://github.com/wildfly/wildfly-common
VCS:            git:https://github.com/wildfly/wildfly-common.git
#!RemoteAsset:  sha256:c1255ceccc2bc1633e61814a04eda5995e7ecef7c60fa0bd57e8704c4e7f9105
Source0:        https://codeload.github.com/wildfly/wildfly-common/tar.gz/refs/tags/%{version}#/wildfly-common-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  mvn(io.smallrye.common:smallrye-common-cpu)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-expression)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-net)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-os)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-ref)
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.smallrye.common:smallrye-common-bom:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)

%description
WildFly Common provides utility classes for networking, concurrency,
platform information, encoding and resource management.

%prep
%autosetup
# New JBoss parents read the compiler release from the POM.
rm build-release-11
%pom_xpath_inject pom:project/pom:properties '<maven.compiler.release>11</maven.compiler.release>'
# Only used by the upstream Javadoc task.
%pom_remove_dep javax.annotation:javax.annotation-api
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :module-info
# Keep the JPMS name required by modular consumers such as JBoss Threads.
%pom_add_plugin :maven-jar-plugin . '
  <configuration>
    <archive><manifestEntries>
      <Automatic-Module-Name>org.wildfly.common</Automatic-Module-Name>
    </manifestEntries></archive>
  </configuration>'
%pom_add_plugin :maven-compiler-plugin . '
  <configuration><annotationProcessors>
    <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
  </annotationProcessors></configuration>'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
