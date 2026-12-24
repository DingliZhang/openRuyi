# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-ws-rs-api
Version:        4.0.0
Release:        %autorelease
Summary:        RESTful web service interfaces for the jakarta.ws.rs namespace
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/jakartaee/rest
VCS:            git:https://github.com/jakartaee/rest.git
#!RemoteAsset:  sha256:1d6f63f241ff485250e8db84d43cecda27a90c9f26f2417d1e78969cad254719
Source0:        https://codeload.github.com/jakartaee/rest/tar.gz/refs/tags/%{version}-RELEASE#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.junit:junit-bom:pom:5.10.2)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)

%description
Jakarta RESTful Web Services 4 defines the jakarta.ws.rs interfaces for
building REST clients and server resources in Jakarta EE applications.

%prep
%autosetup -n rest-%{version}-RELEASE
%pom_xpath_remove "pom:project/pom:modules/pom:module[.!='jaxrs-api']"
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :buildnumber-maven-plugin jaxrs-api
%pom_remove_plugin :maven-source-plugin jaxrs-api
%pom_remove_plugin :maven-javadoc-plugin jaxrs-api
%pom_remove_plugin :maven-jxr-plugin jaxrs-api
%pom_remove_plugin :maven-checkstyle-plugin jaxrs-api
%pom_remove_plugin :glassfish-copyright-maven-plugin jaxrs-api
%pom_xpath_remove pom:Build-Id
%mvn_compat_version jakarta.ws.rs:jakarta.ws.rs-api 4 %{version}

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
