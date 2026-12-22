# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           amazon-kinesis-client
Version:        3.6.0
Release:        %autorelease
Summary:        Kinesis client library for Java stream processors
License:        Apache-2.0
URL:            https://github.com/awslabs/amazon-kinesis-client
VCS:            git:https://github.com/awslabs/amazon-kinesis-client.git
#!RemoteAsset:  sha256:0ca90edc4984a19f824aad0c835170ad39107c5ca6215e405454e64abe3e8d79
Source0:        https://codeload.github.com/awslabs/amazon-kinesis-client/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  protobuf-compiler
BuildRequires:  mvn(com.amazonaws:dynamodb-lock-client)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api) >= 1.60.1
BuildRequires:  mvn(io.opentelemetry:opentelemetry-bom:pom:)
BuildRequires:  mvn(io.reactivex.rxjava3:rxjava)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.projectlombok:lombok)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)
BuildRequires:  mvn(software.amazon.awssdk:annotations)
BuildRequires:  mvn(software.amazon.awssdk:arns)
BuildRequires:  mvn(software.amazon.awssdk:aws-core)
BuildRequires:  mvn(software.amazon.awssdk:cloudwatch)
BuildRequires:  mvn(software.amazon.awssdk:dynamodb)
BuildRequires:  mvn(software.amazon.awssdk:dynamodb-enhanced)
BuildRequires:  mvn(software.amazon.awssdk:http-client-spi)
BuildRequires:  mvn(software.amazon.awssdk:kinesis)
BuildRequires:  mvn(software.amazon.awssdk:netty-nio-client)
BuildRequires:  mvn(software.amazon.awssdk:regions)
BuildRequires:  mvn(software.amazon.awssdk:sdk-core)
BuildRequires:  mvn(software.amazon.awssdk:utils)
BuildRequires:  mvn(software.amazon.glue:schema-registry-common)

%description
The Kinesis Client Library distributes stream shards among workers,
coordinates leases using DynamoDB and records processing metrics in
Amazon CloudWatch.

%prep
%autosetup
%pom_disable_module amazon-kinesis-client-multilang
%pom_remove_plugin :maven-checkstyle-plugin
cd amazon-kinesis-client
# Schema and the deserializer interface are both packaged in common.
%pom_remove_dep software.amazon.glue:schema-registry-serde
%pom_xpath_remove pom:build/pom:extensions
%pom_xpath_replace "//pom:protocArtifact" '<protocExecutable>%{_bindir}/protoc</protocExecutable>'
%pom_remove_plugin :maven-failsafe-plugin
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :proto-backwards-compatibility
%pom_remove_plugin :templating-maven-plugin
# KinesisClientLibraryPackage.java only needs the release version.
cp -a src/main/java-templates/. src/main/java/
sed -i 's/${project.version}/%{version}/g' "$(find src/main/java -name KinesisClientLibraryPackage.java)"

# JDK 23 and later require explicit annotation processing.
%pom_add_plugin :maven-compiler-plugin . '
  <configuration><annotationProcessors>
    <annotationProcessor>lombok.launch.AnnotationProcessorHider$AnnotationProcessor</annotationProcessor>
  </annotationProcessors></configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
