# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx-codegen
Version:        4.5.25
Release:        %autorelease
Summary:        Java API code generator for Vert.x
License:        Apache-2.0
URL:            https://github.com/eclipse-vertx/vertx-codegen
VCS:            git:https://github.com/eclipse-vertx/vertx-codegen.git
#!RemoteAsset:  sha256:26b210b8d6a2acdbe974b7a600da57c3a037656ec17532f8fc163ff2eaad6611
Source0:        https://codeload.github.com/eclipse-vertx/vertx-codegen/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.vertx:vertx-dependencies:pom:)
BuildRequires:  mvn(io.vertx:vertx-docgen)
BuildRequires:  mvn(io.vertx:vertx-parent:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Vert.x Codegen uses annotation processing to create language bindings,
data object converters and metadata for Vert.x APIs.

%prep
%autosetup
# The tests generate converter and technology compatibility kit fixtures.
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :maven-processor-plugin
%pom_xpath_remove "pom:execution[pom:id='add-test-source' or pom:id='package-docs']"
%pom_xpath_remove "pom:descriptor[contains(.,'/tck')]"
%mvn_package :vertx-codegen:jar:processor: __default

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
