# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global bundle_commit 0b49cb831bd737d013bf6eb90e7635fad7acf06e

%global commit 309edab23b1b7cf56f5ada27c4e304026134f081

Name:           cos-java-sdk-v5
Version:        5.6.283.2
Release:        %autorelease
Summary:        Tencent Cloud Object Storage SDK for Java
License:        MIT
URL:            https://github.com/tencentyun/cos-java-sdk-v5
VCS:            git:https://github.com/tencentyun/cos-java-sdk-v5.git
#!RemoteAsset:  sha256:f31b2a3e3de4d16dd56fa35061fe0bf8e862b3b36ffd02415063b6d3317ab1bc
Source0:        https://codeload.github.com/tencentyun/cos-java-sdk-v5/tar.gz/%{commit}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:46ac8d409129f32880bd3170b4808a30a37442ff7ccfe939276481e41c42a7af
Source1:        https://codeload.github.com/tencentyun/cos-java-sdk-v5-bundle/tar.gz/%{bundle_commit}#/cos-api-bundle-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.auth0:java-jwt)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.tencentcloudapi:tencentcloud-sdk-java-kms)
BuildRequires:  mvn(com.thoughtworks.xstream:xstream)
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
%autosetup -n cos-java-sdk-v5-%{commit}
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
# The bundle repository publishes its shading recipe separately from the SDK.
# Resolve the in-tree SDK with the same version as the resulting bundle.
%pom_xpath_set pom:project/pom:version %{version} bundle
%pom_xpath_set "pom:dependency[pom:artifactId='cos_api']/pom:version" %{version} bundle
%pom_remove_plugin -r :central-publishing-maven-plugin
sed -i 's/bcprov-jdk15on/bcprov-jdk18on/g' bundle/pom.xml
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-gpg-plugin
%pom_remove_plugin :cobertura-maven-plugin sdk
%pom_remove_plugin :jacoco-maven-plugin sdk
%pom_remove_plugin :maven-assembly-plugin sdk

%files -f .mfiles
%doc README.md
%license LICENSE bundle/LICENSE

%changelog
%autochangelog
