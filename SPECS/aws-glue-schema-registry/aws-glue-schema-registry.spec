# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aws-glue-schema-registry
Version:        3.0.1
Release:        %autorelease
Summary:        Common AWS Glue Schema Registry classes and deserializer API
License:        Apache-2.0
URL:            https://github.com/awslabs/aws-glue-schema-registry
VCS:            git:https://github.com/awslabs/aws-glue-schema-registry.git
#!RemoteAsset:  sha256:f2e4c16468c1bb47756ea535530dc44cae43f0f8f42d098dc66b9af18755e7aa
Source0:        https://codeload.github.com/awslabs/aws-glue-schema-registry/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(org.apache.avro:avro)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.projectlombok:lombok)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)
BuildRequires:  mvn(software.amazon.awssdk:aws-json-protocol)
BuildRequires:  mvn(software.amazon.awssdk:bom:pom:)
BuildRequires:  mvn(software.amazon.awssdk:glue)
BuildRequires:  mvn(software.amazon.awssdk:url-connection-client)

%description
The common module provides the Glue schema models, configuration,
wire format handling and registry client. The deserializer interface
lets Kinesis applications supply their own format implementation.

%prep
%autosetup
%pom_xpath_remove "pom:modules/pom:module[.!='build-tools' and .!='common']"
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin build-tools
# The common module filters only the release version in its Java template.
%pom_remove_plugin :templating-maven-plugin common
cp -a common/src/main/java-templates/. common/src/main/java/
find common/src/main/java-templates -name '*.java' -printf '%%P\n' | while read -r file; do
    sed -i 's/${project.version}/%{version}/g' "common/src/main/java/$file"
done
# Kinesis accepts an application-supplied deserializer. Expose the upstream
# interface alongside Schema without advertising the full codec module.
api=com/amazonaws/services/schemaregistry/deserializers/GlueSchemaRegistryDeserializer.java
install -Dpm0644 "serializer-deserializer/src/main/java/$api" "common/src/main/java/$api"

# JDK 23 and later require explicit annotation processing.
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" '
  <annotationProcessors>
    <annotationProcessor>lombok.launch.AnnotationProcessorHider$AnnotationProcessor</annotationProcessor>
  </annotationProcessors>'

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
