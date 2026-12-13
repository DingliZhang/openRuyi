# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ongres-scram
Version:        3.4
Release:        %autorelease
Summary:        Java implementation of the SCRAM authentication mechanism
License:        BSD-2-Clause
URL:            https://github.com/ongres/scram
VCS:            git:https://github.com/ongres/scram.git
#!RemoteAsset:  sha256:82f6b9e3a40632555e92e506e2ca8a5b1deed5d57f61362e803d0e2a9c509c8b
Source0:        https://codeload.github.com/ongres/scram/tar.gz/refs/tags/%{version}#/scram-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.ongres.stringprep:saslprep)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)

%description
The SCRAM library implements shared message formats and authentication
mechanisms defined in RFC 5802 and RFC 7677.

%package client
Summary:        SCRAM client for Java

%description client
A Java client for SCRAM authentication used by the PostgreSQL JDBC driver.

%prep
%autosetup -n scram-%{version}
%pom_remove_dep org.junit:junit-bom scram-parent
%pom_change_dep org.junit.jupiter:junit-jupiter org.junit.jupiter:junit-jupiter:any scram-parent
%pom_remove_plugin :maven-enforcer-plugin scram-parent
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-jar-plugin"]/pom:configuration/pom:archive' '
  <manifestEntries>
    <Multi-Release>true</Multi-Release>
  </manifestEntries>' scram-parent

%mvn_package :scram-client client

%files -f .mfiles
%doc README.md CHANGELOG.md
%license LICENSE

%files client -f .mfiles-client
%license LICENSE

%changelog
%autochangelog
