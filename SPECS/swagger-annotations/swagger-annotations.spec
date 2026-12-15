# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           swagger-annotations
Version:        1.6.17
Release:        %autorelease
Summary:        Java annotations for Swagger API descriptions
License:        Apache-2.0
URL:            https://github.com/swagger-api/swagger-core
VCS:            git:https://github.com/swagger-api/swagger-core.git
#!RemoteAsset:  sha256:872eae35ed12e0e1df95aea3861068890a10df849cdf7c97799df1bc39bd48ad
Source0:        https://codeload.github.com/swagger-api/swagger-core/tar.gz/refs/tags/v%{version}#/swagger-core-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)

%description
Swagger annotations describe REST operations, parameters and
data models. Java services use these annotations to supply
documentation for their API definitions.

%prep
%autosetup -n swagger-core-%{version}
# Keep the shared parent and the standalone annotations API.
%pom_xpath_remove "pom:modules/pom:module[. != 'modules/swagger-annotations']"
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :central-publishing-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
