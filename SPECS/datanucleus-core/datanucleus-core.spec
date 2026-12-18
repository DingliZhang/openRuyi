# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global parent_version 6.0.5

Name:           datanucleus-core
Version:        6.0.11
Release:        %autorelease
Summary:        DataNucleus persistence engine and bytecode enhancer
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://www.datanucleus.org/
VCS:            git:https://github.com/datanucleus/datanucleus-core.git
#!RemoteAsset:  sha256:96796858e6b0ea13cc6cbc75df18ea3b374cd6cb9f86d9c90a3b5cbdfb6354c9
Source0:        https://codeload.github.com/datanucleus/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:fc35539fc62548da64f2061090595af6b99828365e1dbcde4925f1e0ad808de7
Source1:        https://codeload.github.com/datanucleus/datanucleus-maven-parent/tar.gz/refs/tags/datanucleus-maven-parent-%{parent_version}#/datanucleus-maven-parent-%{parent_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(javax.cache:cache-api)
BuildRequires:  mvn(javax.enterprise:cdi-api:2)
BuildRequires:  mvn(javax.transaction:javax.transaction-api)
BuildRequires:  mvn(javax.validation:validation-api)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.osgi:org.osgi.core)

%description
DataNucleus provides a persistence engine, metadata management, a plugin
registry and bytecode enhancement for persistent Java classes.

%prep
%autosetup -c -a 1
mv %{name}-%{name}-%{version} core
# Retain the shared parent and its OSGi manifest generation for the plugins.
cp -p datanucleus-maven-parent-datanucleus-maven-parent-%{parent_version}/pom.xml .
%pom_xpath_inject pom:project '<modules><module>core</module></modules>'
%pom_xpath_inject pom:properties '<maven.compiler.release>${maven.compiler.target}</maven.compiler.release>'
%pom_xpath_set pom:parent/pom:version %{parent_version} core
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :findbugs-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin . core
%pom_remove_dep :junit
%pom_remove_dep :log4j-core core
%pom_change_dep javax.enterprise:cdi-api ::2 core
%pom_change_dep log4j:log4j org.apache.logging.log4j:log4j-1.2-api:any core

%files -f .mfiles
%doc core/README.md
%license core/src/main/resources/META-INF/{LICENSE,NOTICE,ASM_LICENSE}.txt

%changelog
%autochangelog
