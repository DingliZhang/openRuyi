# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jodd-util
Version:        6.0.0
Release:        %autorelease
Summary:        Common Java utilities from the Jodd framework
License:        BSD-2-Clause
URL:            https://github.com/oblac/jodd-util
VCS:            git:https://github.com/oblac/jodd-util.git
#!RemoteAsset:  sha256:fdf19650bb7b19b88c5e0a029690776d8bbc0b8063c77276fc4884e44d7cde14
Source0:        https://codeload.github.com/oblac/jodd-util/tar.gz/refs/tags/v%{version}#/jodd-util-v%{version}.tar.gz
#!RemoteAsset:  sha256:9978ae129729cca3631c6357f7f89dada8f02b5a529588c44c75ba6517b9a959
Source1:        https://maven.aliyun.com/repository/central/org/jodd/jodd-util/%{version}/jodd-util-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
Jodd Util provides functions for strings, files, date and time handling,
exceptions, reflection and type conversion.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
