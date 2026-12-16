# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           amazon-kinesis-client
Version:        1.15.3
Release:        %autorelease
Summary:        Kinesis client library for Java stream processors
License:        Apache-2.0
URL:            https://github.com/awslabs/amazon-kinesis-client
VCS:            git:https://github.com/awslabs/amazon-kinesis-client.git
#!RemoteAsset:  sha256:ec4aeecd6ac77c2eb414a77db7dbd1e5d41e58bc22640f96331ef1a0454093e4
Source0:        https://codeload.github.com/awslabs/amazon-kinesis-client/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  protobuf-compiler
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-cloudwatch)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-core)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-dynamodb)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-kinesis)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.projectlombok:lombok)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)

%description
The Kinesis Client Library distributes stream shards among workers,
coordinates leases using DynamoDB and records processing metrics in
CloudWatch. It implements the Java 1.x record processor API.

%prep
%autosetup
# Use the distribution protocol compiler and its architecture-independent schemas.
%pom_xpath_remove pom:build/pom:extensions
%pom_xpath_replace "//pom:protocArtifact" '<protocExecutable>%{_bindir}/protoc</protocExecutable>'
# The dependency plugin only copies native SQLite libraries for tests.
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :maven-failsafe-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
# Current javac requires explicit annotation processing.
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" '
  <annotationProcessors>
    <annotationProcessor>lombok.launch.AnnotationProcessorHider$AnnotationProcessor</annotationProcessor>
  </annotationProcessors>'

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
