# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-servlet-jsp-api-2
Version:        2.3.6
Release:        %autorelease
Summary:        JavaServer Pages API for the javax.servlet.jsp namespace
License:        Apache-2.0 AND (EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0))
URL:            https://jakarta.ee/specifications/pages/
VCS:            git:https://github.com/jakartaee/pages.git
#!RemoteAsset:  sha256:f6ccdf1b6b532c87a17c637a15a029c52ba925d24f6180534b4c43aa13130777
Source0:        https://codeload.github.com/jakartaee/pages/tar.gz/refs/tags/%{version}-RELEASE#/pages-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  api/pom.xml

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.el:jakarta.el-api:3)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)

%description
Jakarta Server Pages 2.3 provides the javax.servlet.jsp classes and tag
extension interfaces used by Java EE servlet containers.

%prep
%autosetup -n pages-%{version}-RELEASE
%pom_change_dep jakarta.servlet:jakarta.servlet-api javax.servlet:javax.servlet-api:any api
%pom_change_dep jakarta.el:jakarta.el-api jakarta.el:jakarta.el-api:3 api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:source' 8 api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:target' 8 api
%pom_remove_plugin :maven-javadoc-plugin api
%mvn_alias jakarta.servlet.jsp:jakarta.servlet.jsp-api javax.servlet.jsp:javax.servlet.jsp-api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
