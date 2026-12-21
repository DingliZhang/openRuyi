# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx-auth
Version:        5.2.5
Release:        %autorelease
Summary:        Authentication and OAuth 2 support for Vert.x
License:        Apache-2.0
URL:            https://github.com/eclipse-vertx/vertx-auth
VCS:            git:https://github.com/eclipse-vertx/vertx-auth.git
#!RemoteAsset:  sha256:1da25de8c7c1f96d76422d69d8136012f171802b81d2e17b6a40618e74da09de
Source0:        https://codeload.github.com/eclipse-vertx/vertx-auth/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipPkg
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -am
BuildOption(build):  -pl
BuildOption(build):  :vertx-auth-oauth2

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.vertx:vertx-codegen-api)
BuildRequires:  mvn(io.vertx:vertx-codegen-json)
BuildRequires:  mvn(io.vertx:vertx-codegen::processor:)
BuildRequires:  mvn(io.vertx:vertx-core)
BuildRequires:  mvn(io.vertx:vertx-core-logging)
BuildRequires:  mvn(io.vertx:vertx-dependencies:pom:)
BuildRequires:  mvn(io.vertx:vertx-docgen-api)
BuildRequires:  mvn(io.vertx:vertx-docgen-processor::processor:)
BuildRequires:  mvn(io.vertx:vertx5-parent:pom:)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(tools.jackson:jackson-bom:pom:)

%description
Vert.x Auth provides client authentication APIs, user and credential
objects, and OAuth 2 and OpenID Connect support.

%prep
%autosetup
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-failsafe-plugin vertx-auth-common

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt

%changelog
%autochangelog
