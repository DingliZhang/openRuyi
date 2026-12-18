# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-messaging-2
Version:        2.0.3
Release:        %autorelease
Summary:        Jakarta Messaging API for the javax.jms namespace
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://jakarta.ee/specifications/messaging/
VCS:            git:https://github.com/eclipse-ee4j/jms-api.git
#!RemoteAsset:  sha256:b627c9b113302c954f5bf3fd6a08cc052ddd711abc1d8fc7641c3aa526fe72d7
Source0:        https://codeload.github.com/eclipse-ee4j/jms-api/tar.gz/refs/tags/%{version}-RELEASE#/jms-api-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  api/pom.xml

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
The Jakarta Messaging 2.0 API defines the interfaces for Java clients
of message brokers. This release uses the javax.jms Java packages.

%prep
%autosetup -n messaging-%{version}-RELEASE
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-javadoc-plugin']" api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
