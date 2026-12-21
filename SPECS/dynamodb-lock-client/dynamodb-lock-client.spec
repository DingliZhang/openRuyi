# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The 1.5.0 version bump has no corresponding upstream tag.
%global commit 914934ee227b06e5e421c2a6674d7c7ec6340058

Name:           dynamodb-lock-client
Version:        1.5.0
Release:        %autorelease
Summary:        Distributed locks backed by Amazon DynamoDB
License:        Apache-2.0
URL:            https://github.com/awslabs/amazon-dynamodb-lock-client
VCS:            git:https://github.com/awslabs/amazon-dynamodb-lock-client.git
#!RemoteAsset:  sha256:6849d960665dddfe391626d32c11e7bb80a69bb4191d2e01bd901fd33b57b54b
Source0:        https://codeload.github.com/awslabs/amazon-dynamodb-lock-client/tar.gz/%{commit}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(software.amazon.awssdk:annotations)
BuildRequires:  mvn(software.amazon.awssdk:auth)
BuildRequires:  mvn(software.amazon.awssdk:aws-core)
BuildRequires:  mvn(software.amazon.awssdk:dynamodb)
BuildRequires:  mvn(software.amazon.awssdk:http-client-spi)
BuildRequires:  mvn(software.amazon.awssdk:regions)
BuildRequires:  mvn(software.amazon.awssdk:sdk-core)

%description
The DynamoDB Lock Client provides advisory leases, heartbeats and
lock management for Java applications sharing a DynamoDB table.

%prep
%autosetup -n amazon-dynamodb-lock-client-%{commit}
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-dependency-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
