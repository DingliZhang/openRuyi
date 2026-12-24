# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           swagger-core
Version:        3.0.0
Release:        %autorelease
Summary:        Swagger Java libraries for OpenAPI 3
License:        Apache-2.0
URL:            https://github.com/swagger-api/swagger-core
VCS:            git:https://github.com/swagger-api/swagger-core.git
#!RemoteAsset:  sha256:ee3d85f65df4dff80fedb1e255b1c50e2c1505ace323f5232a904352d92943bc
Source0:        https://codeload.github.com/swagger-api/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(ch.qos.logback:logback-classic)
BuildRequires:  mvn(ch.qos.logback:logback-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(tools.jackson.core:jackson-databind)
BuildRequires:  mvn(tools.jackson.dataformat:jackson-dataformat-yaml)

%description
Swagger Core provides Java annotations, models and converters for
producing and reading OpenAPI 3 definitions in JSON and YAML.

%prep
%autosetup
rm modules/swagger-gradle-plugin/gradle/wrapper/gradle-wrapper.jar

# Build the OpenAPI 3 libraries together with their shared parent.
%pom_xpath_remove "/pom:project/pom:modules/pom:module[not(.='modules/swagger-annotations' or .='modules/swagger-models' or .='modules/swagger-core')]"
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :central-publishing-maven-plugin

# Weld is only used in the REST integration tests.
%pom_remove_dep org.jboss.weld:weld-core-bom
%pom_change_dep jakarta.annotation:jakarta.annotation-api ::3 modules/swagger-core
%pom_change_dep jakarta.validation:jakarta.validation-api ::3 modules/swagger-core
%pom_change_dep jakarta.xml.bind:jakarta.xml.bind-api ::4 modules/swagger-core
%pom_change_dep org.slf4j:slf4j-api ::2 modules/swagger-core

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
