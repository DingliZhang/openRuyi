# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           tencentcloud-sdk-java
Version:        3.2.77
Release:        %autorelease
Summary:        Tencent Cloud Java client and Key Management Service
License:        Apache-2.0
URL:            https://github.com/tencentcloud/tencentcloud-sdk-java
VCS:            git:https://github.com/tencentcloud/tencentcloud-sdk-java.git
#!RemoteAsset:  sha256:feded9a01f6abd6004acd8274582db9713ef262fba1558c8f8024a0d63cc78ca
Source0:        https://codeload.github.com/tencentcloud/tencentcloud-sdk-java/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:808894ab67665fc93c4f47de656721c3090a43efb138432ca078a9cab6a93886
Source1:        https://maven.aliyun.com/repository/central/com/tencentcloudapi/tencentcloud-sdk-java-common/%{version}/tencentcloud-sdk-java-common-%{version}.pom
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
BuildRequires:  mvn(org.apache.commons:commons-configuration2)

%description
This SDK provides the Tencent Cloud request signing, credential and HTTP
libraries and the Key Management Service client used by Cloud Object Storage.

%prep
%autosetup -n tencentcloud-sdk-java-%{version}
# Build both coordinates from the SDK monorepo.
mkdir -p {common,kms}/src/main/java/com/tencentcloudapi
cp -p %{SOURCE1} common/pom.xml
# KMS is released less frequently than the common client. Its standalone
# POM only requires the common SDK. Build the sources at this exact tag.
cat > kms/pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.tencentcloudapi</groupId>
  <artifactId>tencentcloud-sdk-java-kms</artifactId>
  <version>%{version}</version>
  <dependencies>
    <dependency>
      <groupId>com.tencentcloudapi</groupId>
      <artifactId>tencentcloud-sdk-java-common</artifactId>
      <version>%{version}</version>
    </dependency>
  </dependencies>
</project>
EOF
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
%pom_remove_plugin :central-publishing-maven-plugin common
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-gpg-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
