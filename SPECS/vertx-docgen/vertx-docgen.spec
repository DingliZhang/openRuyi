# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx-docgen
Version:        0.9.4
Release:        %autorelease
Summary:        Asciidoc generator for Vert.x APIs
License:        Apache-2.0
URL:            https://github.com/vert-x3/vertx-docgen
VCS:            git:https://github.com/vert-x3/vertx-docgen.git
#!RemoteAsset:  sha256:cf25745ad38b0c19103834684b0a7465ef4159a8b9d2b8ca462e5c2431864026
Source0:        https://codeload.github.com/vert-x3/vertx-docgen/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  maven-local
BuildRequires:  mvn(io.vertx:vertx-parent:pom:)

%description
This annotation processor generates API documentation from Java code
and Asciidoc templates.

%prep
%autosetup
# The current JDK exposes compiler APIs through the jdk.compiler module.
%pom_remove_dep com.sun:tools
%pom_xpath_set /pom:project/pom:parent/pom:version 22

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
