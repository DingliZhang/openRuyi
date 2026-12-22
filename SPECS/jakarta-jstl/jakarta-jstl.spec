# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-jstl
Version:        3.0.2
Release:        %autorelease
Summary:        Jakarta Standard Tag Library API
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/jakartaee/tags
VCS:            git:https://github.com/jakartaee/tags.git
#!RemoteAsset:  sha256:637df22c37f3af3fa2b9976f9ed7f6e3093e5420e2f0ab11fe0cb5eda7ac09c2
Source0:        https://codeload.github.com/jakartaee/tags/tar.gz/refs/tags/%{version}-RELEASE#/tags-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -f
BuildOption(build):  api/pom.xml

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.tomcat:tomcat-el-api)
BuildRequires:  mvn(org.apache.tomcat:tomcat-jsp-api)
BuildRequires:  mvn(org.apache.tomcat:tomcat-servlet-api)

%description
The Jakarta Standard Tag Library provides JSP tags for flow control,
internationalization, formatting, XML processing and database access.

%prep
%autosetup -n tags-%{version}-RELEASE
%pom_xpath_remove '/pom:project/pom:build|/pom:project/pom:parent' api
%pom_change_dep jakarta.servlet:jakarta.servlet-api org.apache.tomcat:tomcat-servlet-api:any api
%pom_change_dep jakarta.servlet.jsp:jakarta.servlet.jsp-api org.apache.tomcat:tomcat-jsp-api:any api
%pom_change_dep jakarta.el:jakarta.el-api org.apache.tomcat:tomcat-el-api:any api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
