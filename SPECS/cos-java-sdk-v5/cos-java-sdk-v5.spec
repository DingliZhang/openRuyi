# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global bundle_commit c76548dd46965e998b1a13849dd88c637b338d6c

Name:           cos-java-sdk-v5
Version:        5.6.69
Release:        %autorelease
Summary:        Tencent Cloud Object Storage SDK for Java
License:        MIT
URL:            https://github.com/tencentyun/cos-java-sdk-v5
VCS:            git:https://github.com/tencentyun/cos-java-sdk-v5.git
#!RemoteAsset:  sha256:623b75e181b0c41e28512514e9c0b0d203d3656bb348cc5030446f11bfdb51bf
Source0:        https://codeload.github.com/tencentyun/cos-java-sdk-v5/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:3ea8f96f58d9de9e42ae15bc7e242f868c4b63963a8b9fdb43eb58fbf94a662b
Source1:        https://codeload.github.com/tencentyun/cos-java-sdk-v5-bundle/tar.gz/%{bundle_commit}#/cos-api-bundle-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.tencentcloudapi:tencentcloud-sdk-java-kms)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The COS SDK supports object storage and authenticated multipart requests.
This package includes the upstream dependency bundle for Apache Hadoop.

%prep
%autosetup -n cos-java-sdk-v5-%{version}
# This unused import targets a private class from OkHttp 2.
sed -i '/import com.squareup.okhttp.internal.http.HttpMethod;/d' src/main/java/com/qcloud/cos/COS.java
# Jackson now calls the Pascal case strategy UPPER_CAMEL_CASE.
sed -i 's/PropertyNamingStrategy.PASCAL_CASE_TO_CAMEL_CASE/PropertyNamingStrategies.UPPER_CAMEL_CASE/;s/import com.fasterxml.jackson.databind.PropertyNamingStrategy;/import com.fasterxml.jackson.databind.PropertyNamingStrategies;/' \
    src/main/java/com/qcloud/cos/auth/InstanceCredentialsFetcher.java
mkdir sdk bundle
mv src pom.xml sdk/
tar -xf %{SOURCE1} -C bundle --strip-components=1
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.qcloud</groupId>
  <artifactId>cos-aggregator</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>sdk</module>
    <module>bundle</module>
  </modules>
</project>
EOF
%mvn_package :cos-aggregator __noinstall
%pom_change_dep org.bouncycastle:bcprov-jdk15on org.bouncycastle:bcprov-jdk18on:any sdk
sed -i 's/bcprov-jdk15on/bcprov-jdk18on/g' bundle/pom.xml
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-gpg-plugin
%pom_remove_plugin :cobertura-maven-plugin sdk
%pom_remove_plugin :maven-assembly-plugin sdk

%files -f .mfiles
%doc README.md
%license LICENSE bundle/LICENSE

%changelog
%autochangelog
