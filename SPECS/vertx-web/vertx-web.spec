# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx-web
Version:        4.5.25
Release:        %autorelease
Summary:        Asynchronous web client for Vert.x
License:        Apache-2.0
URL:            https://github.com/vert-x3/vertx-web
VCS:            git:https://github.com/vert-x3/vertx-web.git
#!RemoteAsset:  sha256:233d48da5fee447f8ebc9c68ee40e4290c110e40aac7aac409bca0b7b1797b67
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

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.vertx:vertx-auth-common)
BuildRequires:  mvn(io.vertx:vertx-auth-oauth2)
BuildRequires:  mvn(io.vertx:vertx-codegen)
BuildRequires:  mvn(io.vertx:vertx-core)
BuildRequires:  mvn(io.vertx:vertx-dependencies:pom:)
BuildRequires:  mvn(io.vertx:vertx-docgen)
BuildRequires:  mvn(io.vertx:vertx-ext-parent:pom:)
BuildRequires:  mvn(io.vertx:vertx-uri-template)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Vert.x Web Client provides asynchronous HTTP requests, authentication,
URI templates, codecs and response validation.

%prep
%autosetup
# Integration tests exercise live services.
%pom_remove_plugin :maven-failsafe-plugin vertx-web-client

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt

%changelog
%autochangelog
