# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           smallrye-mutiny
Version:        3.3.2
Release:        %autorelease
Summary:        SmallRye reactive programming library
License:        Apache-2.0
URL:            https://github.com/smallrye/smallrye-mutiny
VCS:            git:https://github.com/smallrye/smallrye-mutiny.git
#!RemoteAsset:  sha256:6766067db45bc970fa3a2c0fb5c4e9236ae1f87ed43507e19e8fc87929eb8580
Source0:        https://codeload.github.com/smallrye/smallrye-mutiny/tar.gz/refs/tags/%{version}#/smallrye-mutiny-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.smallrye.common:smallrye-common-annotation)
BuildRequires:  mvn(org.jctools:jctools-core)

%description
Mutiny provides the Uni and Multi types and operators for composing
asynchronous operations and streams.

%prep
%autosetup -n smallrye-mutiny-%{version}
cp -p implementation/pom.xml .
mv implementation/src .
%pom_xpath_remove '/pom:project/pom:parent|/pom:project/pom:build|/pom:project/pom:profiles|pom:dependency[pom:scope="test"]'
%pom_xpath_inject pom:project '<groupId>io.smallrye.reactive</groupId><version>%{version}</version>'
%pom_change_dep io.smallrye.common:smallrye-common-annotation ::any
%pom_change_dep org.jctools:jctools-core ::any

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
