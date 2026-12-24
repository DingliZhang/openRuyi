# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jsonschema2pojo
Version:        1.3.3
Release:        %autorelease
Summary:        Java source generation from JSON Schema
License:        Apache-2.0
URL:            https://www.jsonschema2pojo.org/
VCS:            git:https://github.com/joelittlejohn/jsonschema2pojo.git
#!RemoteAsset:  sha256:5de8c703eadff636300b9e4774b2784d3b51c90d287ead594af83316b8b75d75
Source0:        https://codeload.github.com/joelittlejohn/jsonschema2pojo/tar.gz/refs/tags/jsonschema2pojo-%{version}#/jsonschema2pojo-jsonschema2pojo-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Use the JavaParser 3 AST for generic types, bounds and arrays.
Patch0:         2000-use-system-javaparser-and-codemodel.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(tools.jackson:jackson-bom:pom:)
BuildRequires:  mvn(tools.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.github.javaparser:javaparser-core)
BuildRequires:  mvn(com.google.code.findbugs:findbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(jakarta.json.bind:jakarta.json.bind-api)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(javax.validation:validation-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.glassfish.jaxb:codemodel)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
jsonschema2pojo generates Java classes from JSON Schema or example
documents. This package provides the core library and the Maven plugin
for integrating source generation into a build.

%prep
%autosetup -n %{name}-%{name}-%{version} -p1

%pom_xpath_remove "pom:modules/pom:module[not(.='jsonschema2pojo-core' or .='jsonschema2pojo-maven-plugin')]"
%pom_remove_plugin :central-publishing-maven-plugin
# The core POM inherits test scope for slf4j-simple from the parent.
# Drop the reference before pruning the managed test dependencies below.
%pom_remove_dep org.slf4j:slf4j-simple jsonschema2pojo-core
# Only the plugin tests import JUnit and Hamcrest.
%pom_xpath_inject "pom:dependency[pom:artifactId='junit-jupiter' or pom:artifactId='hamcrest']" '<scope>test</scope>' jsonschema2pojo-maven-plugin
# Keep the two Jackson imports used by the generator. The remaining BOMs
# manage the upstream test harness and the Gradle and Groovy modules.
%pom_xpath_remove "pom:dependency[pom:scope='import' and pom:artifactId!='jackson-bom']"
%pom_xpath_remove -r "pom:dependency[pom:scope='test']"
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-site-plugin jsonschema2pojo-maven-plugin

%pom_change_dep com.google.code.findbugs:annotations :findbugs-annotations:any:provided
%pom_change_dep com.sun.codemodel:codemodel org.glassfish.jaxb:codemodel:any . jsonschema2pojo-core
%pom_change_dep com.google.code.javaparser:javaparser com.github.javaparser:javaparser-core:any . jsonschema2pojo-core

# Validation 2 provides javax.validation and Validation 3 provides jakarta.validation.
%pom_change_dep jakarta.validation:jakarta.validation-api ::3

# Emit the JSON-B 1 annotation names via CodeModel so the generator
# can target javax.json.bind without loading a second API at build time.
%pom_remove_dep javax.json.bind:javax.json.bind-api jsonschema2pojo-core
sed -i -E -e '/^import javax\.json\.bind\.annotation\./d' \
    -e 's/annotate\((Jsonb[A-Za-z]+)\.class\)/annotate(clazz.owner().directClass("javax.json.bind.annotation.\1"))/g' \
    jsonschema2pojo-core/src/main/java/org/jsonschema2pojo/Jsonb1Annotator.java

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
