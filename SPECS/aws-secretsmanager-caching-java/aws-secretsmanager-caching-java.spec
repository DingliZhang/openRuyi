# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aws-secretsmanager-caching-java
Version:        1.0.1
Release:        %autorelease
Summary:        In-memory cache for AWS Secrets Manager clients
License:        Apache-2.0
URL:            https://github.com/aws/aws-secretsmanager-caching-java
VCS:            git:https://github.com/aws/aws-secretsmanager-caching-java.git
#!RemoteAsset:  sha256:166a85e71f12c1b0048c12802b43563c4d945a261e0af1ff447ff7c1be836553
Source0:        https://codeload.github.com/aws/aws-secretsmanager-caching-java/tar.gz/refs/tags/%{version}#/aws-secretsmanager-caching-java-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-secretsmanager)

%description
The Java Secrets Manager cache retrieves secrets with the AWS SDK,
stores recently used values in memory and refreshes them on demand.

%prep
%autosetup -n aws-secretsmanager-caching-java-%{version}

# Skip site checks and the developer-only source and documentation archives.
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :findbugs-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
