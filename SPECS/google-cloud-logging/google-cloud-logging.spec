# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global suite_version 1.100.1

Name:           google-cloud-logging
Version:        3.47.0
Release:        %autorelease
Summary:        Google Cloud Logging client for Java
License:        Apache-2.0
URL:            https://github.com/googleapis/google-cloud-java/tree/main/java-logging
VCS:            git:https://github.com/googleapis/google-cloud-java.git
#!RemoteAsset:  sha256:5df169f496f8eabad5bcd18f35a375983dde79f4b160edfc56a018a9d603d83f
Source0:        https://codeload.github.com/googleapis/google-cloud-java/tar.gz/refs/tags/v%{suite_version}#/google-cloud-java-v%{suite_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.api.grpc:proto-google-common-protos)
BuildRequires:  mvn(com.google.api:api-common)
BuildRequires:  mvn(com.google.api:gax)
BuildRequires:  mvn(com.google.api:gax-grpc)
BuildRequires:  mvn(com.google.auth:google-auth-library-credentials)
BuildRequires:  mvn(com.google.auth:google-auth-library-oauth2-http)
BuildRequires:  mvn(com.google.cloud:google-cloud-core)
BuildRequires:  mvn(com.google.cloud:google-cloud-core-grpc)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.http-client:google-http-client)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util)
BuildRequires:  mvn(io.grpc:grpc-api)
BuildRequires:  mvn(io.grpc:grpc-inprocess)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-context)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.threeten:threetenbp)

%description
The Google Cloud Logging client writes application events and queries
log entries through the Logging API.

%prep
%autosetup -c -T
archive=google-cloud-java-%{suite_version}
tar -xf %{SOURCE0} --strip-components=1 "$archive"/{LICENSE,java-logging}

# Keep the upstream component POMs, including their dependency scopes
# and versioned reactor coordinates, without the release-tool parent.
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.google.cloud</groupId>
  <artifactId>google-cloud-logging-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>java-logging/proto-google-cloud-logging-v2</module>
    <module>java-logging/grpc-google-cloud-logging-v2</module>
    <module>java-logging/google-cloud-logging</module>
    <module>java-logging/google-cloud-logging-bom</module>
  </modules>
</project>
EOF
%mvn_package :google-cloud-logging-reactor __noinstall
%pom_xpath_remove -r -f pom:parent
%pom_xpath_remove -r -f pom:build/pom:plugins
%pom_xpath_remove -r -f pom:build/pom:pluginManagement
%pom_xpath_set -r -f 'pom:dependencies/pom:dependency/pom:version[starts-with(., "$")]' any
%pom_xpath_inject 'pom:dependencies/pom:dependency[not(pom:version)]' '<version>any</version>' java-logging/proto-google-cloud-logging-v2 java-logging/grpc-google-cloud-logging-v2 java-logging/google-cloud-logging
%pom_xpath_set -r "pom:dependencies/pom:dependency[pom:artifactId='proto-google-cloud-logging-v2']/pom:version" %{version}

cp -a java-logging/proto-google-cloud-logging-v2/src/main/proto \
    java-logging/proto-google-cloud-logging-v2/src/main/resources

# The generated sources use JSpecify annotations supplied by the upstream parent.
%pom_add_dep org.jspecify:jspecify:any:provided java-logging/proto-google-cloud-logging-v2 java-logging/google-cloud-logging

%files -f .mfiles
%doc java-logging/README.md
%license LICENSE

%changelog
%autochangelog
