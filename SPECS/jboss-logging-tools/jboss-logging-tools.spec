# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global dev_tools_version 1.0.3.Final

Name:           jboss-logging-tools
Version:        3.0.4.Final
Release:        %autorelease
Summary:        Internationalized logging annotations and processor for JBoss
License:        Apache-2.0
URL:            https://github.com/jboss-logging/jboss-logging-tools
VCS:            git:https://github.com/jboss-logging/jboss-logging-tools.git
#!RemoteAsset:  sha256:9f54c141f3bd8b80adcd1ddd2e42172bb67c23a22b458336d04805b42e8309f1
Source0:        https://codeload.github.com/jboss-logging/jboss-logging-tools/tar.gz/refs/tags/%{version}#/jboss-logging-tools-%{version}.tar.gz
#!RemoteAsset:  sha256:b9843f2ba0f3da65121c5f438fb5fccfb286bd6f1788a5d0511708f287d39c66
Source1:        https://codeload.github.com/jboss-logging/logging-dev-tools/tar.gz/refs/tags/%{dev_tools_version}#/logging-dev-tools-%{dev_tools_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jboss.jdeparser:jdeparser)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)

%description
JBoss Logging Tools provides annotations and a Java annotation processor
for generating type-safe loggers and internationalized message bundles.

%prep
%autosetup -c -a 1
# Build the upstream logging parent with the two libraries. The other
# module from logging-dev-tools only contains editor configuration.
cp -p logging-dev-tools-%{dev_tools_version}/parent-pom/pom.xml .
# JBoss Parent now derives target from release. Keep the original Java 11 target.
%pom_xpath_set pom:properties/pom:maven.compiler.release 11
%pom_xpath_inject pom:project '<modules><module>%{name}-%{version}</module></modules>'
%pom_disable_module docs %{name}-%{version}
%pom_remove_plugin :formatter-maven-plugin %{name}-%{version}
%pom_remove_plugin :impsort-maven-plugin %{name}-%{version}
%pom_remove_dep org.junit:junit-bom %{name}-%{version}
%pom_remove_dep org.junit.jupiter:junit-jupiter %{name}-%{version}/processor

%files -f .mfiles
%doc %{name}-%{version}/README.adoc
%license %{name}-%{version}/LICENSE

%changelog
%autochangelog
