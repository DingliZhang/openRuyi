# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-el
Version:        6.0.1
Release:        %autorelease
Summary:        Jakarta Expression Language API
License:        Apache-2.0 AND (EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0))
URL:            https://jakarta.ee/specifications/expression-language/
VCS:            git:https://github.com/jakartaee/expression-language.git
#!RemoteAsset:  sha256:6fd3f233187ec9192553bb3ce43692b53b0513eb4d6f469933fd1dc09166ecd1
Source0:        https://codeload.github.com/jakartaee/expression-language/tar.gz/refs/tags/%{version}-RELEASE-api#/expression-language-%{version}-RELEASE-api.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)

%description
Jakarta Expression Language provides the APIs for resolving and evaluating
expressions over Java objects, collections and application variables.

%prep
%autosetup -n expression-language-%{version}-RELEASE-api
%pom_disable_module spec
%pom_remove_plugin :maven-enforcer-plugin . api
%pom_remove_plugin :glassfish-copyright-maven-plugin api
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%mvn_package :el-parent __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
