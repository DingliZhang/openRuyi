# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           google-oauth-client
Version:        1.39.0
Release:        %autorelease
Summary:        OAuth 2.0 client library for Java
License:        Apache-2.0
URL:            https://github.com/googleapis/google-oauth-java-client
VCS:            git:https://github.com/googleapis/google-oauth-java-client.git
#!RemoteAsset:  sha256:57cb7dcb6eed7a648f4b55acb4e7a8720adbd83bd80c569cade21ff7e97f89f0
Source0:        https://codeload.github.com/googleapis/google-oauth-java-client/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.http-client:google-http-client)
BuildRequires:  mvn(com.google.http-client:google-http-client-bom:pom:)
BuildRequires:  mvn(com.google.http-client:google-http-client-gson)

%description
The Google OAuth Client Library provides Java applications with access
token management, credential stores and OAuth 2.0 authorization flows.

%prep
%autosetup -n google-oauth-java-client-%{version}
%pom_xpath_replace pom:modules '<modules>
  <module>google-oauth-client</module>
  <module>google-oauth-client-bom</module>
</modules>'
# Keep upstream resource filtering while using the distribution compiler
# and jar plugin. Upstream publication checks require network access.
%pom_xpath_remove -f pom:profiles . google-oauth-client google-oauth-client-bom
%pom_xpath_remove -f pom:build/pom:plugins . google-oauth-client google-oauth-client-bom
%pom_xpath_remove -f pom:build/pom:pluginManagement . google-oauth-client google-oauth-client-bom

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
