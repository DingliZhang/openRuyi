# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-cdi
Version:        5.0.0
Release:        %autorelease
Summary:        Jakarta Contexts and Dependency Injection APIs
License:        Apache-2.0
URL:            https://jakarta.ee/specifications/cdi/
VCS:            git:https://github.com/jakartaee/cdi.git
#!RemoteAsset:  sha256:1a53eb1889334759e2a2f341d173c17889e6489161730ddee0d3c0af90074335
Source0:        https://codeload.github.com/jakartaee/cdi/tar.gz/refs/tags/%{version}#/cdi-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.el:jakarta.el-api)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.interceptor:jakarta.interceptor-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)

%description
Jakarta CDI defines contexts, dependency injection and events for Java
applications. This package includes its language model and Expression
Language integration.

%prep
%autosetup -n cdi-%{version}
%pom_disable_module spec
%pom_disable_module ide-config
%pom_remove_plugin :formatter-maven-plugin
%pom_remove_plugin :impsort-maven-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-source-plugin

# Mirror the upstream relocation POMs for users of the CDI 4 coordinates.
%mvn_alias jakarta.cdi:jakarta.cdi-api jakarta.enterprise:jakarta.enterprise.cdi-api
%mvn_alias jakarta.cdi:jakarta.cdi-el-api jakarta.enterprise:jakarta.enterprise.cdi-el-api
%mvn_alias jakarta.cdi:jakarta.cdi-lang-model-api jakarta.enterprise:jakarta.enterprise.lang-model
%mvn_alias jakarta.cdi:jakarta.cdi-parent jakarta.enterprise:jakarta.enterprise.cdi-parent

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.md

%changelog
%autochangelog
