# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           json-java
Version:        20261213
Release:        %autorelease
Summary:        JSON parser and writer for Java
License:        LicenseRef-openRuyi-Public-Domain
URL:            https://github.com/stleary/JSON-java
VCS:            git:https://github.com/stleary/JSON-java.git
#!RemoteAsset:  sha256:66868a33edfa513f5d5d64dd0291b3c69ee197e3d0baa54c2bde7d84869c2678
Source0:        https://codeload.github.com/stleary/JSON-java/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
The org.json package reads, writes and converts JSON documents and
provides JSON object and array implementations.

%prep
%autosetup -n JSON-java-%{version}
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :moditect-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
