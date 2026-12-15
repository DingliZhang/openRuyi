# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-ws-rs-api3
Version:        3.0.0
Release:        %autorelease
Summary:        RESTful web service interfaces for the jakarta.ws.rs namespace
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/jakartaee/rest
VCS:            git:https://github.com/jakartaee/rest.git
#!RemoteAsset:  sha256:abfe908617842a5cb4223d89ad322e0514900402ea858526b22e70c5a470fdb1
Source0:        https://codeload.github.com/jakartaee/rest/tar.gz/refs/tags/%{version}#/rest-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  jaxrs-api/pom.xml

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)

%description
Jakarta RESTful Web Services 3 defines the jakarta.ws.rs interfaces for
building REST clients and server resources in Jakarta EE applications.

%prep
%autosetup -n rest-%{version}
%pom_remove_plugin :buildnumber-maven-plugin jaxrs-api
%pom_remove_plugin :maven-source-plugin jaxrs-api
%pom_remove_plugin :maven-javadoc-plugin jaxrs-api
%pom_remove_plugin :maven-jxr-plugin jaxrs-api
%pom_remove_plugin :maven-checkstyle-plugin jaxrs-api
%pom_remove_plugin :glassfish-copyright-maven-plugin jaxrs-api
%pom_xpath_remove pom:Build-Id jaxrs-api
%pom_change_dep jakarta.activation:jakarta.activation-api ::2:provided jaxrs-api
%pom_change_dep jakarta.xml.bind:jakarta.xml.bind-api ::4:provided jaxrs-api
%mvn_compat_version jakarta.ws.rs:jakarta.ws.rs-api 3 %{version}

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
