# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           cryptacular
Version:        1.3.0
Release:        %autorelease
Summary:        Java cryptography utilities built on Bouncy Castle
License:        Apache-2.0 OR LGPL-3.0-only
URL:            https://www.cryptacular.org/
VCS:            git:https://github.com/vt-middleware/cryptacular.git
#!RemoteAsset:  sha256:552229833b419020f299b5b3efca8ef6ecd93848f10cccb8fffa03b50e471f52
Source0:        https://codeload.github.com/vt-middleware/cryptacular/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)

%description
Cryptacular supplies Java helpers for certificate and key processing,
encoding, encryption and message digests.

%prep
%autosetup
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :japicmp-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-release-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"
%pom_xpath_remove "pom:dependency[pom:scope='test']"

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-apache2 LICENSE-lgpl NOTICE

%changelog
%autochangelog
