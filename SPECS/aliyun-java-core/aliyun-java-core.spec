# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global central https://maven.aliyun.com/repository/central/com/aliyun

Name:           aliyun-java-core
Version:        0.4.2
Release:        %autorelease
Summary:        Core utilities and tracing API for the Alibaba Cloud Java SDK
License:        Apache-2.0
URL:            https://central.sonatype.com/artifact/com.aliyun/aliyun-java-core
# VCS: No public VCS link available
# The core-service POM points to Alibaba's internal GitLab. Only these
# two modules are needed by the OSS SDK. Use their Maven Central source
# archives and compile the Java files locally, without any binary JARs.
#!RemoteAsset:  sha256:ef9777010921aa7506ba13af85340dc529fb7e200a158a83bffbe9eb4be538ab
Source0:        %{central}/%{name}/%{version}/%{name}-%{version}-sources.jar
#!RemoteAsset:  sha256:736d04251e1e83f70410fb4ccc61b25fd11d9c52cc4889098babe453b1aa7124
Source1:        %{central}/java-trace-api/%{version}/java-trace-api-%{version}-sources.jar
#!RemoteAsset:  sha256:83a3c98b387004eb690aa2b404abcb9b3c8839c66b983f1c641fe35593daf93e
Source2:        %{central}/core-service/%{version}/core-service-%{version}.pom
#!RemoteAsset:  sha256:d40cbb9a55e8ce990ecd6194a3faaa347331d27e7b0de923d8ee7c120efafdb3
Source3:        %{central}/%{name}/%{version}/%{name}-%{version}.pom
#!RemoteAsset:  sha256:9428c5dacc0ffe328de3c9c773bc2be7d808ab1d7a996536a063e190649fac7e
Source4:        %{central}/java-trace-api/%{version}/java-trace-api-%{version}.pom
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
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :cobertura-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
