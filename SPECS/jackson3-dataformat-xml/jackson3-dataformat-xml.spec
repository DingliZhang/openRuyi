# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson3-dataformat-xml
Version:        3.1.9
Release:        %autorelease
Summary:        XML data format for Jackson 3
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-dataformat-xml
VCS:            git:https://github.com/FasterXML/jackson-dataformat-xml.git
#!RemoteAsset:  sha256:0b33c5796b2258507644ca5ad8dbbb593df420f12c38f3af205a52095da9399a
Source0:        https://codeload.github.com/FasterXML/jackson-dataformat-xml/tar.gz/refs/tags/jackson-dataformat-xml-%{version}#/jackson-dataformat-xml-%{version}.tar.gz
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
BuildRequires:  mvn(tools.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)

%description
This Jackson 3 module supports reading and writing XML documents with
the streaming and data binding APIs, using a StAX parser and generator.

%prep
%autosetup -n jackson-dataformat-xml-jackson-dataformat-xml-%{version}
# Omit coverage reports and release metadata from the distribution build.
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :gradle-module-metadata-maven-plugin
%pom_xpath_remove "pom:dependency[pom:scope='test']"

%files -f .mfiles
%doc README.md
%license LICENSE src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
