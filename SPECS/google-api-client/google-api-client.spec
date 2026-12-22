# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           google-api-client
Version:        2.9.4
Release:        %autorelease
Summary:        Google API client library for Java
License:        Apache-2.0
URL:            https://github.com/googleapis/google-api-java-client
VCS:            git:https://github.com/googleapis/google-api-java-client.git
#!RemoteAsset:  sha256:597f72b8fb5f17f8846a6bd3001cd19515540c0ffb04c48da2a7e6625df8341c
Source0:        https://codeload.github.com/googleapis/google-api-java-client/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.auth:google-auth-library-bom:pom:)
BuildRequires:  mvn(com.google.auth:google-auth-library-credentials)
BuildRequires:  mvn(com.google.auth:google-auth-library-oauth2-http)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.http-client:google-http-client)
BuildRequires:  mvn(com.google.http-client:google-http-client-apache-v2)
BuildRequires:  mvn(com.google.http-client:google-http-client-bom:pom:)
BuildRequires:  mvn(com.google.http-client:google-http-client-gson)
BuildRequires:  mvn(com.google.oauth-client:google-oauth-client)
BuildRequires:  mvn(com.google.oauth-client:google-oauth-client-bom:pom:)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(kr.motd.maven:os-maven-plugin)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)

%description
Google API Client supports Java access to Google REST APIs, including
authentication, media uploads and downloads, and JSON error handling.

%prep
%autosetup -n google-api-java-client-%{version}
%pom_xpath_replace pom:modules '<modules>
  <module>google-api-client</module>
  <module>google-api-client-bom</module>
  <module>google-api-client-jackson2</module>
  <module>google-api-client-gson</module>
</modules>'
# Keep upstream resource filtering while using the distribution compiler
# and jar plugin. Upstream publication checks require network access.
%pom_xpath_remove -f pom:profiles . google-api-client google-api-client-bom google-api-client-jackson2 google-api-client-gson
%pom_xpath_remove -f pom:build/pom:plugins . google-api-client google-api-client-bom google-api-client-jackson2 google-api-client-gson
%pom_xpath_remove -f pom:build/pom:pluginManagement . google-api-client google-api-client-bom google-api-client-jackson2 google-api-client-gson

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
