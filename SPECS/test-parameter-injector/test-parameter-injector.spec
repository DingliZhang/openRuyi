# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           test-parameter-injector
Version:        1.18
Release:        %autorelease
Summary:        Parameterized tests for JUnit
License:        Apache-2.0
URL:            https://github.com/google/TestParameterInjector
VCS:            git:https://github.com/google/TestParameterInjector.git
#!RemoteAsset:  sha256:1ac2b28ff38618b3669897eb9799af6a570f37679ea3bff9d33fb04c1ea7bbf5
Source0:        https://codeload.github.com/google/TestParameterInjector/tar.gz/refs/tags/v%{version}#/TestParameterInjector-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
# Use the 3.x lite runtime to avoid a build cycle with the 4.x test suite.
BuildRequires:  mvn(com.google.protobuf:protobuf-javalite:3.25.5)
BuildRequires:  mvn(com.google.truth:truth)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires:  mvn(org.yaml:snakeyaml)

%description
TestParameterInjector runs JUnit tests with values supplied through
parameters, fields or constructors. This package contains the JUnit 4 runner.

%package junit5
Summary:        TestParameterInjector extension for JUnit Jupiter

%description junit5
The Jupiter extension provides parameterized tests for JUnit 5.

%prep
%autosetup -n TestParameterInjector-%{version}
%pom_add_dep com.google.errorprone:error_prone_annotations::provided
%pom_change_dep com.google.protobuf:protobuf-javalite com.google.protobuf:protobuf-javalite:3.25.5:test

%build -p
%mvn_package :test-parameter-injector-junit5 junit5

%files -f .mfiles
%doc README.md CHANGELOG.md
%license LICENSE

%files junit5 -f .mfiles-junit5
%license LICENSE

%changelog
%autochangelog
