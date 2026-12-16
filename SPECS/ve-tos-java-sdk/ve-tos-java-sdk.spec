# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ve-tos-java-sdk
Version:        2.8.9
Release:        %autorelease
Summary:        Volcengine object storage client for Hadoop
License:        Apache-2.0
URL:            https://github.com/volcengine/ve-tos-java-sdk
VCS:            git:https://github.com/volcengine/ve-tos-java-sdk.git
#!RemoteAsset:  sha256:ec6ca4235cc7cf092d959d0ca92506bd95980a4ed694a716b0130853775f986c
Source0:        https://codeload.github.com/volcengine/ve-tos-java-sdk/tar.gz/refs/tags/v%{version}-hadoop#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
This Java client provides upload, download and metadata operations for
Volcengine TOS. The Hadoop edition uses Apache HttpClient for transport.

%prep
%autosetup -n ve-tos-java-sdk-%{version}-hadoop
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
