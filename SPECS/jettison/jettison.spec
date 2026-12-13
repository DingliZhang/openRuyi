# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jettison
Version:        1.5.8
Release:        %autorelease
Summary:        StAX readers and writers for JSON
License:        Apache-2.0
URL:            https://github.com/jettison-json/jettison
VCS:            git:https://github.com/jettison-json/jettison.git
#!RemoteAsset:  sha256:103e0136f185310d97babf0ebf09c5422fe49f892249d2ce5b0793b6adf2eb47
Source0:        https://codeload.github.com/jettison-json/jettison/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(junit:junit)

%description
Jettison reads and writes JSON using the StAX streaming XML interfaces.
It supports mapped and BadgerFish conventions for converting between
JSON and XML.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
