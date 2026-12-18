# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           swagger-core
Version:        2.2.41
Release:        %autorelease
Summary:        Swagger Java libraries for OpenAPI 3
License:        Apache-2.0
URL:            https://github.com/swagger-api/swagger-core
VCS:            git:https://github.com/swagger-api/swagger-core.git
#!RemoteAsset:  sha256:41f9d1d6634869483d816b4c1966eedd1a6d2a9612061ee4296ac9c153e93ed9
Source0:        https://codeload.github.com/swagger-api/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.yaml:snakeyaml)

%description
Swagger Core provides Java annotations, models and converters for
producing and reading OpenAPI 3 definitions in JSON and YAML.

%prep
%autosetup
rm .mvn/wrapper/maven-wrapper.jar modules/swagger-gradle-plugin/gradle/wrapper/gradle-wrapper.jar

# Build the OpenAPI 3 libraries together with their shared parent.
%pom_xpath_remove "/pom:project/pom:modules/pom:module[not(.='modules/swagger-annotations' or .='modules/swagger-models' or .='modules/swagger-core')]"
%pom_xpath_remove "pom:profile[pom:id='java-17-modules']"
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :central-publishing-maven-plugin

# Commons IO and Logback are used only in the test sources and resources.
%pom_xpath_remove "pom:dependency[pom:scope='test']" modules/swagger-{annotations,models,core}
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" modules/swagger-core
%pom_remove_dep :commons-io modules/swagger-core
%pom_remove_dep ch.qos.logback: modules/swagger-core

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
