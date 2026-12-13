# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jopt-simple
Version:        5.0.4
Release:        %autorelease
Summary:        Command-line option parser for Java
License:        MIT
URL:            https://jopt-simple.github.io/jopt-simple/
VCS:            git:https://github.com/jopt-simple/jopt-simple.git
#!RemoteAsset:  sha256:efb97daa0086a8c0d44877e9247a57cce3342dc5c1ed0f7ab0cf5e1a2b4b6a5b
Source0:        https://codeload.github.com/jopt-simple/jopt-simple/tar.gz/refs/tags/jopt-simple-%{version}#/jopt-simple-jopt-simple-%{version}.tar.gz
# The original Continuous Testing Toolkit tag is archived on Google Code.
#!RemoteAsset:  sha256:69e13c7b6d2f734e0ee33cab0826bb5f5edd79515b7a8c3b19bdebd23cf9d8e3
Source1:        https://storage.googleapis.com/google-code-archive-source/v2/code.google.com/infinitest/source-archive.zip#/infinitest.zip
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  unzip

%description
JOpt Simple parses command-line options and arguments in Java programs.
It supports short and long options and automatic help formatting.

%prep
%autosetup -n jopt-simple-jopt-simple-%{version}
%pom_remove_parent
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :pitest-maven
%pom_remove_plugin :cobertura-maven-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-antrun-plugin

# Compile the test helpers directly alongside the JUnit suite.
%pom_remove_dep org.infinitest:continuous-testing-toolkit
%pom_change_dep :hamcrest-all org.hamcrest:hamcrest::test
%pom_add_dep com.google.guava:guava::test
%pom_add_dep commons-lang:commons-lang::test
toolkit=org/infinitest/toolkit
install -d "src/test/java/$toolkit"
unzip -qj %{SOURCE1} "infinitest/tags/continuous-testing-toolkit-1.0/src/main/java/$toolkit/"{Assertions,Block,CollectionMatchers,SameContentsMatcher,EqualsHashCodeTestSupport,StrictEqualsHashCodeTestSupport,UnmodifiableCollectionTestSupport,UnmodifiableListTestSupport}.java \
    -d "src/test/java/$toolkit"

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
