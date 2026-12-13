# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jose4j
Version:        0.9.7
Release:        %autorelease
Summary:        Java implementation of JSON Object Signing and Encryption
License:        Apache-2.0
URL:            https://bitbucket.org/b_c/jose4j
VCS:            git:https://bitbucket.org/b_c/jose4j.git
#!RemoteAsset:  sha256:ed40f7b3eeb15175d337881496d356ff4cd624d6523aeaa9389d2d4f818cb9ff
Source0:        https://bitbucket.org/b_c/jose4j/get/jose4j-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-jdk14)

%description
Jose4j implements JSON Web Signature, JSON Web Encryption, JSON Web Keys
and JSON Web Tokens on top of the Java Cryptography Architecture.

%prep
%autosetup -n b_c-jose4j-287c8b6c9eef
%pom_remove_plugin :central-publishing-maven-plugin
# Tests use SLF4J and do not depend on a specific logging implementation.
%pom_change_dep ch.qos.logback:logback-classic org.slf4j:slf4j-jdk14

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE.txt

%changelog
%autochangelog
