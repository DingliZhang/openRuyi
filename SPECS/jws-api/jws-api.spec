# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jws-api
Version:        1.1.1
Release:        %autorelease
Summary:        Web service annotations for the javax namespace
License:        BSD-3-Clause
URL:            https://github.com/jakartaee/jws-api
VCS:            git:https://github.com/jakartaee/jws-api.git
#!RemoteAsset:  sha256:ab7fb5ca23ab72e7412f1cc2bb309bb68c6c436c1f00ba31b53caa8820e227d7
Source0:        https://codeload.github.com/jakartaee/jws-api/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
The javax.jws annotations describe Java web service endpoints and their
SOAP bindings.

%prep
%autosetup
%pom_remove_plugin :buildnumber-maven-plugin
%pom_xpath_remove pom:Implementation-Build-Id

# JDK 25 supports Java 8 as the oldest target for the base classes.
%pom_xpath_set 'pom:release[text()="7"]' 8

%files -f .mfiles
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
