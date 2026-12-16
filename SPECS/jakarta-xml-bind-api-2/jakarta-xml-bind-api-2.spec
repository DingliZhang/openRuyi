# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-xml-bind-api-2
Version:        2.3.3
Release:        %autorelease
Summary:        XML binding API for the javax namespace
License:        BSD-3-Clause
URL:            https://github.com/jakartaee/jaxb-api
VCS:            git:https://github.com/jakartaee/jaxb-api.git
#!RemoteAsset:  sha256:27c8f940f86f47cbc4e8e28a47645fde957ee0491ace4389ac4c1943077fa79e
Source0:        https://codeload.github.com/jakartaee/jaxb-api/tar.gz/refs/tags/%{version}#/jaxb-api-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)

%description
This API maps Java classes to XML and provides the javax.xml.bind packages
and java.xml.bind module for JAXB 2 applications.

%prep
%autosetup -n jaxb-api-%{version}
%pom_remove_plugin :glassfish-copyright-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-enforcer-plugin jaxb-api
%pom_remove_plugin :buildnumber-maven-plugin jaxb-api
%pom_xpath_remove pom:Implementation-Build-Id jaxb-api
%pom_disable_module jaxb-api-test
# JAXB 2.3.3 retains the javax.xml.bind API after the group change.
%mvn_alias jakarta.xml.bind:jakarta.xml.bind-api javax.xml.bind:jaxb-api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
