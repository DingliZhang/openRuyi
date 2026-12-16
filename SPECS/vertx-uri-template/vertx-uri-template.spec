# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx-uri-template
Version:        4.5.25
Release:        %autorelease
Summary:        URI templates for Vert.x
License:        Apache-2.0 OR EPL-2.0
URL:            https://github.com/eclipse-vertx/vertx-uri-template
VCS:            git:https://github.com/eclipse-vertx/vertx-uri-template.git
#!RemoteAsset:  sha256:7cba0292278dc282d2f596be07d97ed0510fb73f5839544aab76f9024cdeeeab
Source0:        https://codeload.github.com/eclipse-vertx/vertx-uri-template/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipPkg
BuildOption(build):  -Dmaven.compiler.release=11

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
Vert.x URI Template expands URI templates with variables according to
RFC 6570 and provides a fluent URI builder.

%prep
%autosetup

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
