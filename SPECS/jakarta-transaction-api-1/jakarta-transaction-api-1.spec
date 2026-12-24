# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-transaction-api-1
Version:        1.3.3
Release:        %autorelease
Summary:        Java transaction API in the javax.transaction namespace
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://jakarta.ee/specifications/transactions/
VCS:            git:https://github.com/jakartaee/transactions.git
#!RemoteAsset:  sha256:722a435197134d2b6e1e0b14a3ee572d9666557a0f238ad433e97e4ae77a8dd0
Source0:        https://codeload.github.com/jakartaee/transactions/tar.gz/refs/tags/%{version}#/transactions-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  api/pom.xml

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-api:2)
BuildRequires:  mvn(jakarta.interceptor:jakarta.interceptor-api:1)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
Jakarta Transactions 1.3 defines the javax.transaction interfaces and
annotations for transaction boundaries, synchronization and resource
enlistment in Java EE applications.

%prep
%autosetup -n transactions-%{version}
%pom_change_dep jakarta.enterprise:jakarta.enterprise.cdi-api jakarta.enterprise:jakarta.enterprise.cdi-api:2:provided api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:source' 8 api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:target' 8 api
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%mvn_alias jakarta.transaction:jakarta.transaction-api javax.transaction:javax.transaction-api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
