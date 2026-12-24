# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           esri-geometry-api
Version:        2.2.4
Release:        %autorelease
Summary:        Geometry operations for spatial data in Java
License:        Apache-2.0
URL:            https://github.com/Esri/geometry-api-java
VCS:            git:https://github.com/Esri/geometry-api-java.git
#!RemoteAsset:  sha256:22e483677284dfe2217c4f4f4702094182b8f139fe4b626938ae05ec422b3ae6
Source0:        https://codeload.github.com/Esri/geometry-api-java/tar.gz/refs/tags/v%{version}#/geometry-api-java-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)

%description
The Esri Geometry API supports spatial operations, geometry
conversion and spatial predicates in Hadoop applications.

%prep
%autosetup -n geometry-api-java-%{version}
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin

%files -f .mfiles
%doc README.md
%license license.txt

%changelog
%autochangelog
