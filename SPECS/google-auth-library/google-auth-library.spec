# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           google-auth-library
Version:        1.37.1
Release:        %autorelease
Summary:        Google authentication and credentials for Java
License:        Apache-2.0
URL:            https://github.com/googleapis/google-auth-library-java
VCS:            git:https://github.com/googleapis/google-auth-library-java.git
#!RemoteAsset:  sha256:90876257fceedc7b6cd285b43f958c3ec22f65e9730b79d0f11b7a19e2a04891
Source0:        https://codeload.github.com/googleapis/google-auth-library-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:3174fb48d88917a54206883fcc879c46a04159727766edb8d2a749d120a79ee7
Source1:        https://maven.aliyun.com/repository/central/com/google/cloud/google-cloud-shared-config/1.16.1/google-cloud-shared-config-1.16.1.pom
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
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.http-client:google-http-client)
BuildRequires:  mvn(com.google.http-client:google-http-client-bom:pom:)
BuildRequires:  mvn(com.google.http-client:google-http-client-gson)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

# XMvn does not emit requirements from the active slf4j2x profile.
Requires:       mvn(org.slf4j:slf4j-api:2)

%description
The Google Auth Library handles application default credentials, service
accounts and user authentication for Google Cloud client libraries.

%prep
%autosetup -n google-auth-library-java-%{version}
mkdir shared-config
cp -p %{SOURCE1} shared-config/pom.xml
%pom_xpath_inject pom:parent '<relativePath>shared-config/pom.xml</relativePath>'
%pom_xpath_replace pom:modules '<modules>
  <module>shared-config</module>
  <module>credentials</module>
  <module>oauth2_http</module>
  <module>bom</module>
</modules>'
# Keep upstream resource filtering while using the distribution compiler
# and jar plugin. Upstream publication checks require network access.
%pom_xpath_remove -f pom:profiles . shared-config credentials bom
%pom_xpath_remove -f pom:build/pom:plugins . shared-config credentials oauth2_http bom
%pom_xpath_remove -f pom:build/pom:pluginManagement . shared-config credentials oauth2_http bom
%pom_add_dep com.google.auto.value:auto-value:any:provided oauth2_http
%pom_xpath_set "pom:profile[pom:id='slf4j2x']//pom:dependency[pom:artifactId='slf4j-api']/pom:version" 2 oauth2_http

%pom_add_plugin :maven-compiler-plugin oauth2_http '
  <configuration>
    <annotationProcessors>
      <annotationProcessor>com.google.auto.value.processor.AutoValueProcessor</annotationProcessor>
    </annotationProcessors>
  </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
