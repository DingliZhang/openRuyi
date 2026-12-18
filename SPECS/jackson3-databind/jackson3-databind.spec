# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson3-databind
Version:        3.1.9
Release:        %autorelease
Summary:        Data binding for Jackson 3
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-databind
VCS:            git:https://github.com/FasterXML/jackson-databind.git
#!RemoteAsset:  sha256:0e195964d9f0f35343a2733de149878df67986fddf01eb81326b6527a3a60493
Source0:        https://codeload.github.com/FasterXML/jackson-databind/tar.gz/refs/tags/jackson-databind-%{version}#/jackson-databind-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(tools.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(tools.jackson.core:jackson-core)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Jackson Databind maps Java values to and from JSON and provides a JSON tree
model and a module API for extending Jackson 3.

%prep
%autosetup -n jackson-databind-jackson-databind-%{version}
# Omit coverage reports and release metadata from the distribution build.
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :gradle-module-metadata-maven-plugin
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :animal-sniffer-maven-plugin
# The newer JDK profile only adds test sources and changes the release target.
%pom_xpath_remove "pom:profile[pom:id='java21']"

%files -f .mfiles
%doc README.md
%license LICENSE src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
