# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           juniversalchardet
Version:        2.5.2
Release:        %autorelease
Summary:        Java port of the Mozilla universal character set detector
License:        MPL-1.1 OR GPL-2.0-or-later OR LGPL-2.1-or-later
URL:            https://github.com/albfernandez/juniversalchardet
#!RemoteAsset:  sha256:811f33a720aac7096965a7eb3da4a4c12744062c8c08a787c135dbb37c55cd24
Source0:        https://codeload.github.com/albfernandez/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
This library identifies likely character encodings from byte sequences,
files and streams using Mozilla's character set detection algorithm.

%prep
%autosetup
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :spotbugs-maven-plugin

sed -i 's/\r$//' README.md

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
