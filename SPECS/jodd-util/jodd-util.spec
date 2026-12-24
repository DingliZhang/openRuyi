# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jodd-util
Version:        6.3.0
Release:        %autorelease
Summary:        Common Java utilities from the Jodd framework
License:        BSD-2-Clause
URL:            https://github.com/oblac/jodd-util
VCS:            git:https://github.com/oblac/jodd-util.git
#!RemoteAsset:  sha256:eef0f0210dc500f529c7415ec5ae0c4bf50c91d177c8349fbce00ac55cf273cf
Source0:        https://codeload.github.com/oblac/jodd-util/tar.gz/refs/tags/v%{version}#/jodd-util-v%{version}.tar.gz
#!RemoteAsset:  sha256:85a8766df2aa194f2f31517e80d51a059ce98895677b18212fac92a3c21974d6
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
