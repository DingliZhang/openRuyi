# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-datatypes-collections
Version:        2.21.2
Release:        %autorelease
Summary:        Jackson support for Guava collections
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-datatypes-collections
VCS:            git:https://github.com/FasterXML/jackson-datatypes-collections.git
#!RemoteAsset:  sha256:ab436cbd650d7b191372f150c9889a366ec75bef62833c489a4f09925c5c27ad
Source0:        https://codeload.github.com/FasterXML/jackson-datatypes-collections/tar.gz/refs/tags/jackson-datatypes-collections-%{version}#/jackson-datatypes-collections-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -pl
BuildOption(build):  guava
BuildOption(build):  -am

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
This Jackson module maps immutable collections, multimaps, optionals
and other Guava data types to and from JSON.

%prep
%autosetup -n jackson-datatypes-collections-jackson-datatypes-collections-%{version}

%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :gradle-module-metadata-maven-plugin
%pom_remove_plugin -r :moditect-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
