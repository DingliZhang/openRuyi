# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           spec-version-maven-plugin
Version:        1.5
Release:        %autorelease
Summary:        Maven plugin for deriving Java specification metadata
License:        CDDL-1.1 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/javaee/spec-version-maven-plugin
VCS:            git:https://github.com/javaee/spec-version-maven-plugin.git
#!RemoteAsset:  sha256:5a8de88c0fd9fd9e10899f4676ca2fcbdff3ab763f1c709e397c64c6d7348370
Source0:        https://codeload.github.com/javaee/spec-version-maven-plugin/tar.gz/refs/tags/%{version}#/spec-version-maven-plugin-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.java:jvnet-parent:pom:)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)

%description
This plugin calculates specification and implementation versions for
Java and Jakarta API modules and validates the resulting manifest entries.

%prep
%autosetup
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 8
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 8
# These repository checks require upstream copyright and formatting tools.
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-checkstyle-plugin']"
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='glassfish-copyright-maven-plugin']"

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
