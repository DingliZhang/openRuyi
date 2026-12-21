# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           tencentcloud-sdk-java
Version:        3.2.76
Release:        %autorelease
Summary:        Tencent Cloud Java client and Key Management Service
License:        Apache-2.0
URL:            https://github.com/tencentcloud/tencentcloud-sdk-java
VCS:            git:https://github.com/tencentcloud/tencentcloud-sdk-java.git
#!RemoteAsset:  sha256:b08857c056d675f5107a148fcf55ca5795ee7f1716467b87c80d687d8a05489c
Source0:        https://codeload.github.com/tencentcloud/tencentcloud-sdk-java/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:8ecf9b8ca7e31809c4dc2cc8510b736b0b5122a7155457ef3872eb70df434dcd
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
