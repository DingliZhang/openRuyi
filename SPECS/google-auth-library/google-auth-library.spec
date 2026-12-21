# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global suite_version 1.100.1

Name:           google-auth-library
Version:        1.61.0
Release:        %autorelease
Summary:        Google authentication and credentials for Java
License:        Apache-2.0
URL:            https://github.com/googleapis/google-cloud-java/tree/main/google-auth-library-java
VCS:            git:https://github.com/googleapis/google-cloud-java.git
#!RemoteAsset:  sha256:5df169f496f8eabad5bcd18f35a375983dde79f4b160edfc56a018a9d603d83f
Source0:        https://codeload.github.com/googleapis/google-cloud-java/tar.gz/refs/tags/v%{suite_version}#/google-cloud-java-v%{suite_version}.tar.gz
#!RemoteAsset:  sha256:1bafae72e2be7950d5956b39385cb967b23ae1e9d6f52f28a46a5fa44b2f83b0
Source1:        https://maven.aliyun.com/repository/central/com/google/cloud/google-cloud-shared-config/1.17.0/google-cloud-shared-config-1.17.0.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.cloud:native-image-shared-config:pom:)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava:33.8.0-jre)
BuildRequires:  mvn(com.google.guava:guava-bom:pom:33.8.0-jre)
BuildRequires:  mvn(com.google.http-client:google-http-client)
BuildRequires:  mvn(com.google.http-client:google-http-client-bom:pom:)
BuildRequires:  mvn(com.google.http-client:google-http-client-gson)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.11.4)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

# XMvn does not emit requirements from the active slf4j2x profile.
Requires:       mvn(org.slf4j:slf4j-api:2)

%description
The Google Auth Library handles application default credentials, service
accounts and user authentication for Google Cloud client libraries.

%package -n google-api-common
Version:        2.77.0
Summary:        Common utilities for Google APIs in Java
License:        BSD-3-Clause

%description -n google-api-common
This library supplies the common annotations, futures and callbacks used
by the authentication and GAX libraries.

%prep
%autosetup -c -T
archive=google-cloud-java-%{suite_version}
tar -xf %{SOURCE0} --strip-components=1 "$archive"/{LICENSE,google-auth-library-java,sdk-platform-java/api-common-java}
cp -a google-auth-library-java/. .
# Auth depends on API Common and GAX depends on Auth. Build API Common
# from the same monorepo tag here to avoid a dependency on GAX.
mv sdk-platform-java/api-common-java .
%pom_remove_parent api-common-java
%pom_xpath_set 'pom:dependencies/pom:dependency/pom:version[starts-with(., "$")]' any api-common-java
%pom_xpath_set "pom:dependency[pom:artifactId='guava']/pom:version" 33.8.0-jre api-common-java
%mvn_package :api-common google-api-common
%mvn_file :api-common sdk-platform-java/api-common
mkdir shared-config
cp -p %{SOURCE1} shared-config/pom.xml
%pom_xpath_inject pom:parent '<relativePath>shared-config/pom.xml</relativePath>'
%pom_xpath_inject pom:parent '<relativePath>../shared-config/pom.xml</relativePath>' bom
%pom_xpath_replace pom:modules '<modules>
  <module>shared-config</module>
  <module>api-common-java</module>
  <module>credentials</module>
  <module>oauth2_http</module>
  <module>bom</module>
</modules>'
# Keep upstream resource filtering while using the distribution compiler
# and jar plugin. Upstream publication checks require network access.
%pom_xpath_remove -f pom:profiles . shared-config credentials bom
%pom_xpath_remove -f pom:build/pom:plugins . api-common-java shared-config credentials oauth2_http bom
%pom_xpath_remove -f pom:build/pom:pluginManagement . api-common-java shared-config credentials oauth2_http bom
%pom_add_dep com.google.auto.value:auto-value:any:provided api-common-java oauth2_http
%pom_xpath_set "pom:profile[pom:id='slf4j2x']//pom:dependency[pom:artifactId='slf4j-api']/pom:version" 2 oauth2_http

%pom_add_plugin :maven-compiler-plugin api-common-java oauth2_http '
  <configuration>
    <annotationProcessors>
      <annotationProcessor>com.google.auto.value.processor.AutoValueProcessor</annotationProcessor>
    </annotationProcessors>
  </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%files -n google-api-common -f .mfiles-google-api-common
%doc api-common-java/README.md
%license api-common-java/LICENSE

%changelog
%autochangelog
