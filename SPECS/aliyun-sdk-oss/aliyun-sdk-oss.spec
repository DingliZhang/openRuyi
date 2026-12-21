# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aliyun-sdk-oss
Version:        3.18.5
Release:        %autorelease
Summary:        Java SDK for Alibaba Cloud Object Storage Service
License:        Apache-2.0
URL:            https://github.com/aliyun/aliyun-oss-java-sdk
VCS:            git:https://github.com/aliyun/aliyun-oss-java-sdk.git
#!RemoteAsset:  sha256:ba0abd402c92140f2540566ad56a586d0dac8be138860a93079475fcd72464a8
Source0:        https://codeload.github.com/aliyun/aliyun-oss-java-sdk/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.aliyun:aliyun-java-sdk-core)
BuildRequires:  mvn(com.aliyun:aliyun-java-sdk-kms)
BuildRequires:  mvn(com.aliyun:aliyun-java-sdk-ram)
BuildRequires:  mvn(com.aliyun:java-trace-api)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.jdom:jdom2)

%description
The OSS SDK provides authentication, object, bucket, and multipart
transfer operations for the Hadoop Alibaba Cloud filesystem.

%prep
%autosetup -n aliyun-oss-java-sdk-%{version}
# The system compiler supports Java 8 as its oldest target.
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 8
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 8
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-gpg-plugin
# The Failsafe executions run integration tests against the OSS service.
%pom_remove_plugin :maven-failsafe-plugin

%files -f .mfiles
%doc README.md
%license META-INF/LICENSE.txt

%changelog
%autochangelog
