# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aws-s3-accessgrants-java-plugin
Version:        2.1.0
Release:        %autorelease
Summary:        Access Grants client plugin for Amazon S3
License:        Apache-2.0
URL:            https://github.com/aws/aws-s3-accessgrants-plugin-java-v2
VCS:            git:https://github.com/aws/aws-s3-accessgrants-plugin-java-v2.git
#!RemoteAsset:  sha256:77fa52fbc7e6a916c4162c248277f5e61dbb6a3fb643048d8d768ec5451bbc81
Source0:        https://codeload.github.com/aws/aws-s3-accessgrants-plugin-java-v2/tar.gz/055db1a9674d6250d2603c3cce1e6b85525e853f#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j-impl)
BuildRequires:  mvn(software.amazon.awssdk:cloudwatch-metric-publisher)
BuildRequires:  mvn(software.amazon.awssdk:http-auth-spi)
BuildRequires:  mvn(software.amazon.awssdk:iam)
BuildRequires:  mvn(software.amazon.awssdk:identity-spi)
BuildRequires:  mvn(software.amazon.awssdk:s3)
BuildRequires:  mvn(software.amazon.awssdk:s3control)
BuildRequires:  mvn(software.amazon.awssdk:sts)

%description
The Amazon S3 Access Grants plugin obtains temporary credentials from
S3 Access Grants for requests made through AWS SDK for Java 2.x.

%prep
%autosetup -n aws-s3-accessgrants-plugin-java-v2-055db1a9674d6250d2603c3cce1e6b85525e853f
# The system Caffeine package provides the credential cache.
%pom_remove_plugin :maven-shade-plugin

%files -f .mfiles
%doc README.md README_CACHE.md
%license LICENSE NOTICE THIRD-PARTY-LICENSES

%changelog
%autochangelog
