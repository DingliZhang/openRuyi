# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           tencentcloud-sdk-java
Version:        3.1.1138
Release:        %autorelease
Summary:        Tencent Cloud Java client and Key Management Service
License:        Apache-2.0
URL:            https://github.com/tencentcloud/tencentcloud-sdk-java
VCS:            git:https://github.com/tencentcloud/tencentcloud-sdk-java.git
#!RemoteAsset:  sha256:d3015d042685fb83e7dd124e678bee22685bb13e6c00f8bcafb54430a9f0239c
Source0:        https://codeload.github.com/tencentcloud/tencentcloud-sdk-java/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:7c075441dd050675089a2acf33c4ce6078cd65127019557268d85bf9177d0083
Source1:        https://maven.aliyun.com/repository/central/com/tencentcloudapi/tencentcloud-sdk-java-common/%{version}/tencentcloud-sdk-java-common-%{version}.pom
#!RemoteAsset:  sha256:fb8d9db0450bd48e25dfedf6c04bdc2d7e64a550784fc9112964ad8e17659e36
Source2:        https://maven.aliyun.com/repository/central/com/tencentcloudapi/tencentcloud-sdk-java-kms/%{version}/tencentcloud-sdk-java-kms-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.squareup.okhttp3:logging-interceptor)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.ini4j:ini4j)

%description
This SDK provides the Tencent Cloud request signing, credential and HTTP
libraries and the Key Management Service client used by Cloud Object Storage.

%prep
%autosetup -n tencentcloud-sdk-java-%{version}
# Use the upstream service-specific POMs with the monorepo's sources.
mkdir -p {common,kms}/src/main/java/com/tencentcloudapi
cp -p %{SOURCE1} common/pom.xml
cp -p %{SOURCE2} kms/pom.xml
for service in common kms; do
    mv src/main/java/com/tencentcloudapi/$service "$service/src/main/java/com/tencentcloudapi/"
done
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.tencentcloudapi</groupId>
  <artifactId>tencentcloud-aggregator</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>common</module>
    <module>kms</module>
  </modules>
</project>
EOF
%mvn_package :tencentcloud-aggregator __noinstall
%pom_xpath_set -r "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 8
%pom_xpath_set -r "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 8
%pom_remove_plugin -r :nexus-staging-maven-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-gpg-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
