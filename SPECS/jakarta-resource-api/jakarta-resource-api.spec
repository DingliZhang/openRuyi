# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-resource-api
Version:        1.7.4
Release:        %autorelease
Summary:        Java Connector Architecture API in the javax.resource namespace
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://jakarta.ee/specifications/connectors/
VCS:            git:https://github.com/jakartaee/connectors.git
#!RemoteAsset:  sha256:de1a40b6a4dadfea0f9e9ba42b4cf0876d5ba011970b5f75cf4efad083678dfa
Source0:        https://codeload.github.com/jakartaee/connectors/tar.gz/refs/tags/%{version}#/connectors-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -f -- -f api/pom.xml

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
Jakarta Connectors 1.7 defines the javax.resource interfaces for resource
adapters, connection management and transactions with enterprise
information systems.

%prep
%autosetup -n connectors-%{version}
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:source' 8 api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:target' 8 api
%pom_remove_plugin :maven-javadoc-plugin api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
