# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           dnsjava
Version:        3.7.1
Release:        %autorelease
Summary:        Java implementation of the Domain Name System
License:        BSD-3-Clause
URL:            https://github.com/dnsjava/dnsjava
VCS:            git:https://github.com/dnsjava/dnsjava.git
#!RemoteAsset:  sha256:0aec063dfd0e63d2d9364f41711223cadda5a01084402104f4349d978a9e5b2e
Source0:        https://codeload.github.com/dnsjava/dnsjava/tar.gz/refs/tags/v%{version}#/dnsjava-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(net.java.dev.jna:jna-platform)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.projectlombok:lombok)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
dnsjava supports DNS queries, zone transfers, dynamic updates, record
parsing and DNSSEC validation. It also provides caching resolvers and
an implementation of the Java address resolver interface.

%prep
%autosetup

# Keep the Lombok processor for all Java releases. jcstress only processes tests.
%pom_xpath_remove "pom:annotationProcessorPaths/pom:path[pom:artifactId='jcstress-core']"
# Delombok is used only to generate Javadoc.
%pom_remove_plugin :lombok-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
# Omit release publishing, code quality reports and test agent setup.
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :properties-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :japicmp-maven-plugin
%pom_remove_plugin :forbiddenapis
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-dependency-plugin

%files -f .mfiles
%doc README.adoc USAGE.md EXAMPLES.md
%license LICENSE

%changelog
%autochangelog
