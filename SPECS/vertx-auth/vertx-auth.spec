# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx-auth
Version:        4.5.25
Release:        %autorelease
Summary:        Authentication and OAuth 2 support for Vert.x
License:        Apache-2.0
URL:            https://github.com/eclipse-vertx/vertx-auth
VCS:            git:https://github.com/eclipse-vertx/vertx-auth.git
#!RemoteAsset:  sha256:97986d714bcd85fa7b6f956067cc94719230a759df9a7f16a786f4d28494ae7b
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

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.vertx:vertx-codegen)
BuildRequires:  mvn(io.vertx:vertx-core)
BuildRequires:  mvn(io.vertx:vertx-dependencies:pom:)
BuildRequires:  mvn(io.vertx:vertx-docgen)
BuildRequires:  mvn(io.vertx:vertx-ext-parent:pom:)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Vert.x Auth provides client authentication APIs, user and credential
objects, and OAuth 2 and OpenID Connect support.

%prep
%autosetup
# Failsafe runs integration tests against external providers.
%pom_remove_plugin -f :maven-failsafe-plugin vertx-auth-{common,oauth2}

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt

%changelog
%autochangelog
