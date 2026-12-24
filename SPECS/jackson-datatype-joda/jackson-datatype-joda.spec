# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-datatype-joda
Version:        2.23.1
Release:        %autorelease
Summary:        Jackson support for Joda-Time
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-datatype-joda
VCS:            git:https://github.com/FasterXML/jackson-datatype-joda.git
#!RemoteAsset:  sha256:fcd642d2df04c51830d1c4ab9d862169dbd0314a9d1db5032782c6178058ce42
Source0:        https://codeload.github.com/FasterXML/jackson-datatype-joda/tar.gz/refs/tags/jackson-datatype-joda-%{version}#/jackson-datatype-joda-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
The Jackson Joda module serializes and deserializes Joda-Time dates,
times, durations and intervals as JSON.

%prep
%autosetup -n jackson-datatype-joda-jackson-datatype-joda-%{version}

%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :gradle-module-metadata-maven-plugin
%pom_remove_plugin -r :moditect-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
