# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           reload4j
Version:        1.2.27
Release:        %autorelease
Summary:        Logging library compatible with the Log4j 1.2 API
License:        Apache-2.0
URL:            https://reload4j.qos.ch/
VCS:            git:https://github.com/qos-ch/reload4j.git
#!RemoteAsset:  sha256:cbe8d6aea358da26d23f76ca7935eb1835d419df3578ebbee2985350f02e3631
Source0:        https://codeload.github.com/qos-ch/reload4j/tar.gz/refs/tags/v_%{version}#/%{name}-v_%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.sun.mail:javax.mail)
BuildRequires:  mvn(jakarta.jms:jakarta.jms-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Reload4j implements the Log4j 1.2 logging API. It includes appenders for
files, sockets, JDBC, JMS and SMTP.

%prep
%autosetup -n %{name}-v_%{version}
%pom_xpath_set pom:properties/pom:jdk.version 8
%pom_remove_plugin :maven-toolchains-plugin
%pom_remove_plugin :central-publishing-maven-plugin
%pom_xpath_remove 'pom:profile[pom:id="toolchains"]'
%pom_remove_plugin :maven-source-plugin

# Jakarta Messaging 2.0 and JavaMail 1.6 still export the javax APIs.
%pom_change_dep javax.jms:javax.jms-api jakarta.jms:jakarta.jms-api:any
%pom_change_dep javax.mail:mail com.sun.mail:javax.mail:any
%pom_xpath_remove "pom:execution[pom:id='bundle-test-jar']"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
