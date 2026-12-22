# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global suite_version 1.100.1

Name:           sdk-platform-java
Version:        2.86.0
Release:        %autorelease
Summary:        Google Cloud SDK platform libraries for Java
License:        Apache-2.0
URL:            https://github.com/googleapis/google-cloud-java/tree/main/sdk-platform-java
VCS:            git:https://github.com/googleapis/google-cloud-java.git
#!RemoteAsset:  sha256:5df169f496f8eabad5bcd18f35a375983dde79f4b160edfc56a018a9d603d83f
Source0:        https://codeload.github.com/googleapis/google-cloud-java/tar.gz/refs/tags/v%{suite_version}#/google-cloud-java-v%{suite_version}.tar.gz
# Load the legacy App Engine URL Fetch transport from its container.
Patch2001:      2001-load-appengine-transport-in-container.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.api:api-common)
BuildRequires:  mvn(com.google.api-client:google-api-client)
BuildRequires:  mvn(com.google.api.grpc:proto-google-common-protos)
BuildRequires:  mvn(com.google.auth:google-auth-library-credentials)
BuildRequires:  mvn(com.google.auth:google-auth-library-oauth2-http)
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.http-client:google-http-client)
BuildRequires:  mvn(com.google.http-client:google-http-client-gson)
BuildRequires:  mvn(com.google.j2objc:j2objc-annotations)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util)
BuildRequires:  mvn(io.grpc:grpc-alts)
BuildRequires:  mvn(io.grpc:grpc-api)
BuildRequires:  mvn(io.grpc:grpc-auth)
BuildRequires:  mvn(io.grpc:grpc-googleapis)
BuildRequires:  mvn(io.grpc:grpc-inprocess)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.opencensus:opencensus-api)
BuildRequires:  mvn(io.opencensus:opencensus-contrib-http-util)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(org.graalvm.sdk:nativeimage)
BuildRequires:  mvn(org.conscrypt:conscrypt-openjdk)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.threeten:threetenbp)

%description
The IAM, GAX and Cloud Core libraries provide authentication,
request retry, paging and transport adapters for Google Cloud Java clients.
This build uses the common protocol definitions from google-common-protos.

%prep
%autosetup -c -T -N
archive=google-cloud-java-%{suite_version}
tar -xf %{SOURCE0} --strip-components=1 "$archive"/{LICENSE,sdk-platform-java,java-iam}
cp -a sdk-platform-java/. .
%autopatch -p1
# App Engine Standard Java 7 supplies UrlFetchTransport in its container.
# Other JVMs use NetHttpTransport. Keep the former selectable at runtime.
# Keep the upstream component POMs, including their dependency scopes
# and versioned reactor coordinates, without the release-tool parent.
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.google.cloud</groupId>
  <artifactId>sdk-platform-java-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>java-iam/proto-google-iam-v1</module>
    <module>java-iam/grpc-google-iam-v1</module>
    <module>gax-java/gax</module>
    <module>gax-java/gax-httpjson</module>
    <module>gax-java/gax-grpc</module>
    <module>gax-java/gax-bom</module>
    <module>java-core/google-cloud-core</module>
    <module>java-core/google-cloud-core-http</module>
    <module>java-core/google-cloud-core-grpc</module>
    <module>java-core/google-cloud-core-bom</module>
  </modules>
</project>
EOF
%mvn_package :sdk-platform-java-reactor __noinstall
%pom_xpath_remove -r -f pom:parent
%pom_xpath_inject pom:project '<groupId>com.google.api</groupId>' gax-java/gax gax-java/gax-httpjson gax-java/gax-grpc
%pom_xpath_remove -r -f pom:build/pom:plugins
%pom_xpath_remove -r -f pom:build/pom:pluginManagement
%pom_xpath_set -r -f 'pom:dependencies/pom:dependency/pom:version[starts-with(., "$")]' any
%pom_xpath_inject 'pom:dependencies/pom:dependency[not(pom:version)]' '<version>any</version>' java-iam/proto-google-iam-v1 java-iam/grpc-google-iam-v1 gax-java/gax gax-java/gax-httpjson gax-java/gax-grpc java-core/google-cloud-core java-core/google-cloud-core-http java-core/google-cloud-core-grpc
%pom_xpath_set -r "pom:dependencies/pom:dependency[pom:artifactId='gax']/pom:version" 2.94.0
%pom_xpath_set -r "pom:dependencies/pom:dependency[pom:artifactId='gax-grpc']/pom:version" 2.94.0
%pom_xpath_set -r "pom:dependencies/pom:dependency[pom:artifactId='gax-httpjson']/pom:version" 2.94.0
%pom_xpath_set -r "pom:dependencies/pom:dependency[pom:artifactId='google-cloud-core']/pom:version" 2.84.0
%pom_xpath_set -r "pom:dependencies/pom:dependency[pom:artifactId='proto-google-iam-v1']/pom:version" 1.80.0
%pom_change_dep -r io.grpc:grpc-netty-shaded io.grpc:grpc-netty
%pom_change_dep org.conscrypt:conscrypt-openjdk-uber org.conscrypt:conscrypt-openjdk:any gax-java/gax-httpjson
%pom_xpath_set -r "pom:dependency[pom:artifactId='slf4j-api']/pom:version" 2
for part in gax-java/gax gax-java/gax-httpjson gax-java/gax-grpc java-core/google-cloud-core; do
    %pom_add_dep com.google.auto.value:auto-value:any:provided "$part"
    %pom_add_plugin :maven-compiler-plugin "$part" '
      <configuration>
        <annotationProcessors>
          <annotationProcessor>com.google.auto.value.processor.AutoValueProcessor</annotationProcessor>
        </annotationProcessors>
      </configuration>'
done

# Add source protocol definitions to the IAM message JAR.
cp -a java-iam/proto-google-iam-v1/src/main/proto java-iam/proto-google-iam-v1/src/main/resources

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
