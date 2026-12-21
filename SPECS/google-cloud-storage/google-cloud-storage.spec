# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global suite_version 1.100.1

Name:           google-cloud-storage
Version:        2.82.0
Release:        %autorelease
Summary:        Google Cloud Storage libraries for Java
License:        Apache-2.0
URL:            https://github.com/googleapis/google-cloud-java/tree/main/java-storage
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
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-xml)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires:  mvn(com.google.api-client:google-api-client)
BuildRequires:  mvn(com.google.api.grpc:proto-google-common-protos)
BuildRequires:  mvn(com.google.api.grpc:proto-google-iam-v1)
BuildRequires:  mvn(com.google.api:api-common)
BuildRequires:  mvn(com.google.api:gax)
BuildRequires:  mvn(com.google.api:gax-grpc)
BuildRequires:  mvn(com.google.apis:google-api-services-storage)
BuildRequires:  mvn(com.google.auth:google-auth-library-credentials)
BuildRequires:  mvn(com.google.auth:google-auth-library-oauth2-http)
BuildRequires:  mvn(com.google.cloud.opentelemetry:exporter-metrics)
BuildRequires:  mvn(com.google.cloud:google-cloud-core)
BuildRequires:  mvn(com.google.cloud:google-cloud-core-grpc)
BuildRequires:  mvn(com.google.cloud:google-cloud-core-http)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(com.google.http-client:google-http-client)
BuildRequires:  mvn(com.google.http-client:google-http-client-gson)
BuildRequires:  mvn(com.google.http-client:google-http-client-jackson2)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util)
BuildRequires:  mvn(io.grpc:grpc-api)
BuildRequires:  mvn(io.grpc:grpc-core)
BuildRequires:  mvn(io.grpc:grpc-googleapis)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-opentelemetry)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-rls)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.grpc:grpc-xds)
BuildRequires:  mvn(io.opencensus:opencensus-api)
BuildRequires:  mvn(io.opentelemetry.contrib:opentelemetry-gcp-resources)
BuildRequires:  mvn(io.opentelemetry.semconv:opentelemetry-semconv)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-context)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-common)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-extension-autoconfigure-spi)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-metrics)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.threeten:threetenbp)

%description
These libraries provide object and bucket operations, streaming transfers
and storage control APIs through the HTTP and gRPC transports supported by
Google Cloud Storage.

%prep
%autosetup -c -T
archive=google-cloud-java-%{suite_version}
tar -xf %{SOURCE0} --strip-components=1 "$archive"/{LICENSE,java-storage}
cp -a java-storage/. .
# Keep the upstream component POMs, including their dependency scopes
# and versioned reactor coordinates, without the release-tool parent.
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.google.cloud</groupId>
  <artifactId>google-cloud-storage-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>proto-google-cloud-storage-v2</module>
    <module>grpc-google-cloud-storage-v2</module>
    <module>gapic-google-cloud-storage-v2</module>
    <module>google-cloud-storage</module>
    <module>proto-google-cloud-storage-control-v2</module>
    <module>grpc-google-cloud-storage-control-v2</module>
    <module>google-cloud-storage-control</module>
    <module>google-cloud-storage-bom</module>
  </modules>
</project>
EOF
%mvn_package :google-cloud-storage-reactor __noinstall
%pom_xpath_remove -r -f pom:parent
%pom_xpath_inject pom:project '<groupId>com.google.cloud</groupId>' google-cloud-storage
%pom_xpath_remove -r -f pom:build/pom:plugins
%pom_xpath_remove -r -f pom:build/pom:pluginManagement
%pom_xpath_set -r -f 'pom:dependencies/pom:dependency/pom:version[starts-with(., "$")]' any
%pom_xpath_inject 'pom:dependencies/pom:dependency[not(pom:version)]' '<version>any</version>' proto-google-cloud-storage-v2 grpc-google-cloud-storage-v2 gapic-google-cloud-storage-v2 google-cloud-storage proto-google-cloud-storage-control-v2 grpc-google-cloud-storage-control-v2 google-cloud-storage-control
%pom_xpath_set -r "pom:dependencies/pom:dependency[pom:artifactId='gapic-google-cloud-storage-v2']/pom:version" %{version}
%pom_xpath_set -r "pom:dependencies/pom:dependency[pom:artifactId='grpc-google-cloud-storage-control-v2']/pom:version" %{version}
%pom_xpath_set -r "pom:dependencies/pom:dependency[pom:artifactId='grpc-google-cloud-storage-v2']/pom:version" %{version}
%pom_xpath_set -r "pom:dependencies/pom:dependency[pom:artifactId='proto-google-cloud-storage-control-v2']/pom:version" %{version}
%pom_xpath_set -r "pom:dependencies/pom:dependency[pom:artifactId='proto-google-cloud-storage-v2']/pom:version" %{version}
%pom_change_dep -r io.grpc:grpc-netty-shaded io.grpc:grpc-netty

for module in proto-google-cloud-storage-v2 proto-google-cloud-storage-control-v2; do
    mkdir -p "$module/src/main/resources"
    cp -a "$module/src/main/proto/." "$module/src/main/resources/"
done

# The generated sources use JSpecify annotations supplied by the upstream parent.
%pom_add_dep org.jspecify:jspecify:any:provided proto-google-cloud-storage-v2 proto-google-cloud-storage-control-v2 gapic-google-cloud-storage-v2 google-cloud-storage-control google-cloud-storage

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
