# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-mail-api
Version:        2.1.5
Release:        %autorelease
Summary:        Jakarta Mail API for mail clients and servers
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/jakartaee/mail-api
VCS:            git:https://github.com/jakartaee/mail-api.git
#!RemoteAsset:  sha256:3f3eb57cb6c9bc1a8714bf5f0eaa780a1201bc183f95f1ba18f9cfc09be8a809
Source0:        https://codeload.github.com/jakartaee/mail-api/tar.gz/refs/tags/%{version}#/mail-api-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  api/pom.xml
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)

%description
Jakarta Mail defines the jakarta.mail interfaces and classes for
composing, sending and receiving electronic mail. Applications select
a provider for the required mail protocols.

%prep
%autosetup -n mail-api-%{version}
%pom_change_dep jakarta.activation:jakarta.activation-api ::2 api
%pom_remove_plugin :buildnumber-maven-plugin api
%pom_xpath_remove pom:Implementation-Build-Id api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
