# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jetty-reactive-httpclient
Version:        4.1.5
Release:        %autorelease
Summary:        Reactive Streams adapter for the Jetty HTTP client
License:        Apache-2.0
URL:            https://github.com/jetty-project/jetty-reactive-httpclient
VCS:            git:https://github.com/jetty-project/jetty-reactive-httpclient.git
#!RemoteAsset:  sha256:38c5429a8d6aa1829484068b8d567d592cce991bc27bfe903f40335526131033
Source0:        https://codeload.github.com/jetty-project/jetty-reactive-httpclient/tar.gz/refs/tags/%{version}#/jetty-reactive-httpclient-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.jetty:jetty-client:12)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
Jetty Reactive HTTP Client exposes Jetty requests and responses through
the Reactive Streams API, including backpressure for streaming bodies.

%prep
%autosetup
%pom_xpath_set pom:properties/pom:jetty-version 12
%pom_xpath_set pom:properties/pom:slf4j-version 2
# Njord is only required to publish to remote Maven repositories.
%pom_xpath_remove pom:build/pom:extensions
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :jacoco-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
