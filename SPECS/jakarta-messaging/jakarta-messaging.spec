# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-messaging
Version:        3.1.0
Release:        %autorelease
Summary:        Jakarta Messaging API for the jakarta.jms namespace
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/jakartaee/messaging
VCS:            git:https://github.com/jakartaee/messaging.git
#!RemoteAsset:  sha256:f658c4674527eb6fd7cc227aa4d7b3625507cb849b55e13fa0d3c48ff698aead
Source0:        https://codeload.github.com/jakartaee/messaging/tar.gz/refs/tags/%{version}-RELEASE#/messaging-%{version}-RELEASE.tar.gz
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
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)

%description
The Jakarta Messaging API defines interfaces for Java applications that
send and receive messages through a messaging provider.

%prep
%autosetup -n messaging-%{version}-RELEASE
# Build the API module without the specification publishing plugins.
%pom_xpath_remove '/pom:project/pom:build|/pom:project/pom:parent' api
%pom_change_dep jakarta.annotation:jakarta.annotation-api ::3 api
%mvn_compat_version jakarta.jms:jakarta.jms-api 3 %{version}

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
