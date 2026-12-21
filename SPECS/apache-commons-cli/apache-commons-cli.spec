# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1

Name:           apache-commons-cli
Version:        1.11.0
Release:        %autorelease
Summary:        Java command-line argument parser
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-cli/
VCS:            git:https://github.com/apache/commons-cli.git
#!RemoteAsset:  sha256:b2bb70c9e1103590e4371319bd404e96f74f5b14bd8c4b023498326608d2e96e
Source0:        https://archive.apache.org/dist/commons/cli/source/commons-cli-%{version}-src.tar.gz
BuildArch:      noarch

BuildRequires:  jurand
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.mockito:mockito-core)
%endif

%description
Java command-line argument parser.

%prep
%autosetup -n commons-cli-%{version}-src

%mvn_alias : org.apache.commons:commons-cli

# JUnit Pioneer is unavailable in the bootstrap repository.
%pom_remove_dep org.junit-pioneer:junit-pioneer
jurand -i -s -a src/test -n DefaultLocale

# The examples use Commons Text, which is unnecessary for the CLI library.
%pom_remove_dep org.apache.commons:commons-text
rm -r src/test/java/org/apache/commons/cli/example
rm src/test/java/org/apache/commons/cli/help/HelpFormatterTest.java
%pom_add_dep org.apache.commons:commons-lang3:any:test

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
