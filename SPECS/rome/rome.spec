# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rome
Version:        1.19.0
Release:        %autorelease
Summary:        Java library for reading and writing RSS and Atom feeds
License:        Apache-2.0
URL:            https://github.com/rometools/rome
VCS:            git:https://github.com/rometools/rome.git
#!RemoteAsset:  sha256:66ae247da136c9242b32828bc07f08c6b6cb708e300f992d11b7aa23ed85f35e
Source0:        https://codeload.github.com/rometools/rome/tar.gz/refs/tags/%{version}#/rome-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jdom:jdom2)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
ROME reads and writes RSS and Atom feeds. It provides a common model
for syndication formats and utilities for working with XML feeds.

%prep
%autosetup -n rome-%{version}
%pom_xpath_set pom:properties/pom:revision %{version}
%pom_xpath_remove "pom:modules/pom:module[.!='rome' and .!='rome-utils']"
%pom_xpath_remove -r '/pom:project/pom:build|/pom:project/pom:profiles'
%pom_xpath_remove -r "pom:dependency[pom:scope='test']"

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
