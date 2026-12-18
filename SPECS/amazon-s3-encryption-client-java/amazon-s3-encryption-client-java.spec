# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           amazon-s3-encryption-client-java
Version:        4.0.0
Release:        %autorelease
Summary:        Client-side encryption library for Amazon S3
License:        Apache-2.0
URL:            https://github.com/aws/amazon-s3-encryption-client-java
VCS:            git:https://github.com/aws/amazon-s3-encryption-client-java.git
#!RemoteAsset:  sha256:9574c40ae4f6360adbb1c19ecb7f32cfadbf17d3c2b1529ff851b422fae3ce7e
Source0:        https://codeload.github.com/aws/amazon-s3-encryption-client-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-bom:pom:)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(com.sun.xml.messaging.saaj:saaj-impl)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(software.amazon.awssdk.crt:aws-crt)
BuildRequires:  mvn(software.amazon.awssdk:bom:pom:)
BuildRequires:  mvn(software.amazon.awssdk:kms)
BuildRequires:  mvn(software.amazon.awssdk:s3)

%description
The S3 encryption client implements authenticated client-side encryption
and key management for S3 objects with the AWS SDK for Java.

%prep
%autosetup
# openRuyi packages the maintained JCIP annotations.
%pom_change_dep net.jcip:jcip-annotations com.github.stephenc.jcip:jcip-annotations
%pom_remove_plugin :build-helper-maven-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :jacoco-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
