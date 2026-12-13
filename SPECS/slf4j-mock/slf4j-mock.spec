# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global slf4j_version 1.7.36

Name:           slf4j-mock
Version:        2.3.0
Release:        %autorelease
Summary:        Mockito support for the SLF4J 1.7 logging API
License:        Apache-2.0 AND MIT
URL:            https://github.com/s4u/slf4j-mock
VCS:            git:https://github.com/s4u/slf4j-mock.git
#!RemoteAsset:  sha256:b1e5a7f3a0841bf93e0b24c226bc2c4c8772ea184fb03cff4c1b8bb85555ab28
Source0:        https://codeload.github.com/s4u/slf4j-mock/tar.gz/refs/tags/v%{version}#/slf4j-mock-v%{version}.tar.gz
#!RemoteAsset:  sha256:a2deaffa191c81abbf830d4060eb84129f31b9b3b945b7791344e8875b595286
Source1:        https://codeload.github.com/qos-ch/slf4j/tar.gz/refs/tags/v_%{slf4j_version}#/slf4j-v_%{slf4j_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -pl :slf4j-mock -am

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.simplify4u:parent:pom:)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
SLF4J Mock provides a logging binding and Mockito integration for
capturing and verifying log events in tests.

%prep
%autosetup
# RPMs provide the dependencies and their signatures.
%pom_remove_plugin :pgpverify-maven-plugin

# Use the exact Java sources selected by the upstream unpack execution.
%pom_remove_plugin :maven-dependency-plugin slf4j-mock
src=slf4j-v_%{slf4j_version}/slf4j-simple/src/main/java/org/slf4j/impl
tar -xf %{SOURCE1} slf4j-v_%{slf4j_version}/LICENSE.txt \
    "$src"/{OutputChoice,SimpleLogger,SimpleLoggerConfiguration}.java
cp -p "$src"/*.java slf4j-mock/src/main/java/org/slf4j/impl/
cp -p slf4j-v_%{slf4j_version}/LICENSE.txt LICENSE-slf4j.txt

# The shared test templates run in the concrete binding's test suite.
%mvn_package :slf4j-mock-tests __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE.txt LICENSE-slf4j.txt

%changelog
%autochangelog
