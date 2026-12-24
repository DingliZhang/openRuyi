# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jax-ws-api
Version:        2.3.3
Release:        %autorelease
Summary:        XML Web Services API for the javax namespace
License:        BSD-3-Clause
URL:            https://github.com/jakartaee/jax-ws-api
VCS:            git:https://github.com/jakartaee/jax-ws-api.git
#!RemoteAsset:  sha256:261e4fe41dd871c7ae422b6bd8feb3b033435f1a77f296dcae85e23b19fb347e
Source0:        https://codeload.github.com/jakartaee/jax-ws-api/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  api/pom.xml

BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.jws:jakarta.jws-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(jakarta.xml.soap:jakarta.xml.soap-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
The javax.xml.ws API defines web service clients, endpoints and handlers
for SOAP and XML-based communication.

%prep
%autosetup
%pom_remove_plugin :glassfish-copyright-maven-plugin api
%pom_remove_plugin :maven-enforcer-plugin api
%pom_remove_plugin :buildnumber-maven-plugin api
%pom_xpath_remove pom:Implementation-Build-Id api

%mvn_alias jakarta.xml.ws:jakarta.xml.ws-api javax.xml.ws:jaxws-api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
