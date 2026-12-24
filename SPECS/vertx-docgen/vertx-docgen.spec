# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx-docgen
Version:        0.9.9
Release:        %autorelease
Summary:        Asciidoc generator for Vert.x APIs
License:        Apache-2.0
URL:            https://github.com/vert-x3/vertx-docgen
VCS:            git:https://github.com/vert-x3/vertx-docgen.git
#!RemoteAsset:  sha256:0c168512f93bbe302a5a7d80bf313fef2ae66a55e8af31da24a05250a49321ab
Source0:        https://codeload.github.com/vert-x3/vertx-docgen/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  maven-local
BuildRequires:  mvn(io.vertx:vertx5-parent:pom:)

%description
This annotation processor generates API documentation from Java code
and Asciidoc templates.

%prep
%autosetup
%mvn_package :vertx-docgen-processor:jar:processor: __default

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
