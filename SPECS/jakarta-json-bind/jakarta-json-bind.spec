# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-json-bind
Version:        3.0.4
Release:        %autorelease
Summary:        Jakarta JSON Binding API
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://jakarta.ee/specifications/jsonb/
VCS:            git:https://github.com/jakartaee/jsonb-api.git
#!RemoteAsset:  sha256:a7561e68677cc64ccf912aafd15a2527986bccd77a4709a0bc78d0f9e837429a
Source0:        https://codeload.github.com/jakartaee/jsonb-api/tar.gz/refs/tags/%{version}#/jsonb-api-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -DbuildNumber=499e095b69d1c3b74eb6f42e58dcf05430e1eaab

BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.json:jakarta.json-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)
# module-info requires the JSON Processing API at run time.
Requires:       mvn(jakarta.json:jakarta.json-api)

%description
Jakarta JSON Binding defines the interfaces and annotations for mapping
Java objects to and from JSON using a JSON-B provider.

%prep
%autosetup -n jsonb-api-%{version}
%pom_xpath_remove "pom:modules/pom:module[.!='api']"
%pom_remove_plugin :buildnumber-maven-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%pom_remove_plugin :maven-jxr-plugin api
%pom_remove_plugin :glassfish-copyright-maven-plugin api
%pom_remove_plugin :bnd-baseline-maven-plugin api
%pom_remove_plugin :spotbugs-maven-plugin api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
