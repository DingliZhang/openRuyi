# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx-web
Version:        5.2.5
Release:        %autorelease
Summary:        Asynchronous web client for Vert.x
License:        Apache-2.0
URL:            https://github.com/vert-x3/vertx-web
VCS:            git:https://github.com/vert-x3/vertx-web.git
#!RemoteAsset:  sha256:662f74ee6618fbb12b1663ee06f2b80938fa152ebaded417313ccf9c9415f1e7
Source0:        https://codeload.github.com/vert-x3/vertx-web/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipPkg
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -am
BuildOption(build):  -pl
BuildOption(build):  :vertx-web-client

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.vertx:vertx-auth-common)
BuildRequires:  mvn(io.vertx:vertx-auth-oauth2)
BuildRequires:  mvn(io.vertx:vertx-codegen-api)
BuildRequires:  mvn(io.vertx:vertx-codegen-json)
BuildRequires:  mvn(io.vertx:vertx-codegen::processor:)
BuildRequires:  mvn(io.vertx:vertx-core)
BuildRequires:  mvn(io.vertx:vertx-core-logging)
BuildRequires:  mvn(io.vertx:vertx-dependencies:pom:)
BuildRequires:  mvn(io.vertx:vertx-docgen-api)
BuildRequires:  mvn(io.vertx:vertx-docgen-processor::processor:)
BuildRequires:  mvn(io.vertx:vertx-uri-template)
BuildRequires:  mvn(io.vertx:vertx5-parent:pom:)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(tools.jackson:jackson-bom:pom:)

%description
Vert.x Web Client provides asynchronous HTTP requests, authentication,
URI templates, codecs and response validation.

%prep
%autosetup
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-failsafe-plugin vertx-web-client

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt

%changelog
%autochangelog
