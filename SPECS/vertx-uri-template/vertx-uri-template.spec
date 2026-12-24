# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx-uri-template
Version:        5.2.5
Release:        %autorelease
Summary:        URI templates for Vert.x
License:        Apache-2.0 OR EPL-2.0
URL:            https://github.com/eclipse-vertx/vertx-uri-template
VCS:            git:https://github.com/eclipse-vertx/vertx-uri-template.git
#!RemoteAsset:  sha256:49d87899ab7428b9a067aa6d9c5a43b3d4c1a6bd7c5e226353005fe83e48a1a3
Source0:        https://codeload.github.com/eclipse-vertx/vertx-uri-template/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipPkg
BuildOption(build):  -Dmaven.compiler.release=11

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
Vert.x URI Template expands URI templates with variables according to
RFC 6570 and provides a fluent URI builder.

%prep
%autosetup
%pom_remove_plugin :maven-assembly-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
