# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 0.2.11-beta
%global central https://maven.aliyun.com/repository/central/com/aliyun

Name:           aliyun-java-core
Version:        0.2.11~beta
Release:        %autorelease
Summary:        Core utilities and tracing API for the Alibaba Cloud Java SDK
License:        Apache-2.0
URL:            https://central.sonatype.com/artifact/com.aliyun/aliyun-java-core
# VCS: No public VCS link available
# The core-service POM points to Alibaba's internal GitLab. Only these
# two modules are needed by the OSS SDK. Use their Maven Central source
# archives and compile the Java files locally, without any binary JARs.
#!RemoteAsset:  sha256:575aad9b43c2a067567ac78fd5677bf013841d84c6e70ab9593622f9e4cefd43
Source0:        %{central}/%{name}/%{upstream_version}/%{name}-%{upstream_version}-sources.jar
#!RemoteAsset:  sha256:940b2145dc91b468e2bef2c53d82d979bfb6b736d07d666557f6faca7dedc7b2
Source1:        %{central}/java-trace-api/%{upstream_version}/java-trace-api-%{upstream_version}-sources.jar
#!RemoteAsset:  sha256:a58872f6fce7354a8aef3b24d2039adcc9e05ba8edee5d66089356a3aed2da6a
Source2:        %{central}/core-service/%{upstream_version}/core-service-%{upstream_version}.pom
#!RemoteAsset:  sha256:b722d5788609edf3f71452de73a2475f38f2785733556cf6d9ac223d155024a3
Source3:        %{central}/%{name}/%{upstream_version}/%{name}-%{upstream_version}.pom
#!RemoteAsset:  sha256:a0270e814479151c1cc3b02a4d440f75398892ec05a3468b7396df2d7cc388e3
Source4:        %{central}/java-trace-api/%{upstream_version}/java-trace-api-%{upstream_version}.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source5:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(org.dom4j:dom4j)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  unzip

%description
Shared Java SDK classes for request handling, serialization and logging,
together with the tracing interfaces used by the Alibaba Cloud OSS SDK.

%prep
%setup -q -c -T
cp -p %{SOURCE5} LICENSE
cp -p %{SOURCE2} pom.xml
# Recreate the two source trees from the published source archives.
mkdir -p %{name}/src/main/java java-trace-api/src/main/java
unzip -q %{SOURCE0} '*.java' -d %{name}/src/main/java
unzip -q %{SOURCE1} '*.java' -d java-trace-api/src/main/java
cp -p %{SOURCE3} %{name}/pom.xml
cp -p %{SOURCE4} java-trace-api/pom.xml
%pom_xpath_remove "pom:modules/pom:module[. != 'aliyun-java-core' and . != 'java-trace-api']"
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :cobertura-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
