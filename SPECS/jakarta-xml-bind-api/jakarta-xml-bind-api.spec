# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-xml-bind-api
Version:        4.0.6
Release:        %autorelease
Summary:        XML Binding API for the jakarta.xml.bind namespace
License:        BSD-3-Clause
URL:            https://github.com/jakartaee/jaxb-api
VCS:            git:https://github.com/jakartaee/jaxb-api.git
#!RemoteAsset:  sha256:5480e6be17abb9c26f1f31acdc0ee024c85fd9bdee5bae5b1bf21ffdea5b171a
Source0:        https://codeload.github.com/jakartaee/jaxb-api/tar.gz/refs/tags/%{version}#/jaxb-api-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:2.0.6)

%description
Jakarta XML Binding 4 provides Java interfaces and annotations for
mapping Java objects to and from XML in the Jakarta namespace.

%prep
%autosetup -n jaxb-api-%{version}
%pom_remove_plugin :glassfish-copyright-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-enforcer-plugin api
%pom_remove_plugin :buildnumber-maven-plugin api
%pom_xpath_remove pom:Implementation-Build-Id api
%pom_xpath_set pom:activation.version 2
%mvn_compat_version jakarta.xml.bind:* 4 %{version}

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
