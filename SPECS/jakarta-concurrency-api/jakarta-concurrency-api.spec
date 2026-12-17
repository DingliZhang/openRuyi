# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-concurrency-api
Version:        3.1.1
Release:        %autorelease
Summary:        Jakarta Concurrency API
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/jakartaee/concurrency
VCS:            git:https://github.com/jakartaee/concurrency.git
#!RemoteAsset:  sha256:8a76c1e22ef5577d0c62eea1ae431bc284d2e3e32f6835b8ed13dba8dc7baf48
Source0:        https://codeload.github.com/jakartaee/concurrency/tar.gz/refs/tags/%{version}#/concurrency-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-api)
BuildRequires:  mvn(jakarta.interceptor:jakarta.interceptor-api)

%description
Jakarta Concurrency defines container-managed executors, schedulers,
thread factories and context propagation services.

%prep
%autosetup -n concurrency-%{version}
# Build the API separately from the specification, TCK and release tooling.
cp -p api/pom.xml .
mv api/src .
%pom_xpath_remove '/pom:project/pom:build|/pom:project/pom:parent'
%pom_xpath_inject pom:project '<groupId>jakarta.enterprise.concurrent</groupId><version>%{version}</version>'
%pom_xpath_inject "pom:dependency[pom:artifactId='jakarta.interceptor-api']" '<version>2.2.0</version>'
%pom_xpath_inject "pom:dependency[pom:artifactId='jakarta.enterprise.cdi-api']" '<version>4.1.0</version>'
%pom_remove_dep junit:junit

%files -f .mfiles
%doc README.adoc
%license LICENSE.md NOTICE.adoc

%changelog
%autochangelog
