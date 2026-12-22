# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aws-java-sdk
Version:        1.12.797
Release:        %autorelease
Summary:        AWS SDK for Java 1.x client libraries
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-java
VCS:            git:https://github.com/aws/aws-sdk-java.git
#!RemoteAsset:  sha256:06dd9155d8e0b3d9f5c065afda706a77d46e23d61649557387436d1d54e6e075
Source0:        https://codeload.github.com/aws/aws-sdk-java/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Djre.version=8
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -pl
BuildOption(build):  .,aws-java-sdk-bom,jmespath-java,aws-java-sdk-core,aws-java-sdk-kms,aws-java-sdk-s3,aws-java-sdk-dynamodb,aws-java-sdk-sts,aws-java-sdk-secretsmanager,aws-java-sdk-kinesis,aws-java-sdk-cloudwatch,aws-java-sdk-s3control,aws-java-sdk-glue,aws-java-sdk-kinesisvideo,aws-java-sdk-cloudformation,aws-java-sdk-sns,aws-java-sdk-sqs,aws-java-sdk-iam,aws-java-sdk-ec2,aws-java-sdk-logs,aws-java-sdk-athena,aws-java-sdk-emr,aws-java-sdk-lambda
BuildOption(build):  -am

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-cbor)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)

%description
The original AWS SDK for Java provides clients for applications that
use the com.amazonaws APIs. Services include S3, AWS Key Management
Service, Secrets Manager, DynamoDB, CloudWatch and Kinesis.

%prep
%autosetup -n aws-sdk-java-%{version}
# The javax binding API left the JDK after Java 8.
%pom_add_dep javax.xml.bind:jaxb-api aws-java-sdk-core
%pom_add_dep jakarta.annotation:jakarta.annotation-api::provided

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
