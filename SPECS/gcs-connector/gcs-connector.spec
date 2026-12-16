# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           gcs-connector
Version:        2.2.28
Release:        %autorelease
Summary:        Google Cloud Storage connector for Hadoop
License:        Apache-2.0
URL:            https://github.com/GoogleCloudDataproc/hadoop-connectors
VCS:            git:https://github.com/GoogleCloudDataproc/hadoop-connectors.git
#!RemoteAsset:  sha256:96c5817368385ba5085f05e5a0c10289d1f430de615f6e38b6e824a01569b5f9
Source0:        https://codeload.github.com/GoogleCloudDataproc/hadoop-connectors/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Phadoop3
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.api-client:google-api-client-jackson2)
BuildRequires:  mvn(com.google.api.grpc:grpc-google-cloud-storage-v2)
BuildRequires:  mvn(com.google.api.grpc:proto-google-iam-v1)
BuildRequires:  mvn(com.google.api:gax-grpc)
BuildRequires:  mvn(com.google.apis:google-api-services-iamcredentials)
BuildRequires:  mvn(com.google.apis:google-api-services-storage)
BuildRequires:  mvn(com.google.auth:google-auth-library-oauth2-http)
BuildRequires:  mvn(com.google.auto.service:auto-service)
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.cloud:google-cloud-core)
BuildRequires:  mvn(com.google.cloud:google-cloud-storage)
BuildRequires:  mvn(com.google.cloud:google-cloud-storage-bom:pom:)
BuildRequires:  mvn(com.google.cloud:google-cloud-storage-control)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.flogger:flogger)
BuildRequires:  mvn(com.google.flogger:flogger-system-backend)
BuildRequires:  mvn(com.google.flogger:google-extensions)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.http-client:google-http-client-jackson2)
BuildRequires:  mvn(com.google.oauth-client:google-oauth-client)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util)
BuildRequires:  mvn(io.grpc:grpc-alts)
BuildRequires:  mvn(io.grpc:grpc-api)
BuildRequires:  mvn(io.grpc:grpc-census)
BuildRequires:  mvn(io.grpc:grpc-context)
BuildRequires:  mvn(io.grpc:grpc-core)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.grpc:grpc-xds)
BuildRequires:  mvn(io.opencensus:opencensus-contrib-grpc-metrics)
BuildRequires:  mvn(io.opencensus:opencensus-exporter-stats-stackdriver)
BuildRequires:  mvn(io.opencensus:opencensus-impl)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-runtime)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
The connector implements Hadoop FileSystem and AbstractFileSystem for
Google Cloud Storage. It includes the GCS I/O and credential utilities
used by Hadoop applications and data processing engines.

%prep
%autosetup -n hadoop-connectors-%{version}
# Build the Hadoop 3 variant and both shared libraries in a single
# reactor using the upstream code generators and shading rules.
%pom_xpath_replace pom:modules '
  <modules>
    <module>util</module>
    <module>util-hadoop</module>
    <module>gcsio</module>
    <module>gcs</module>
  </modules>'
# Maven validates each managed coordinate once. The Hadoop 3 profile
# repeats the same hadoop-client-api version and scope.
%pom_xpath_remove "pom:profile[pom:id='hadoop3']//pom:dependency[pom:artifactId='hadoop-client-api'][2]"
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_change_dep io.grpc:grpc-netty-shaded io.grpc:grpc-netty . gcsio
%mvn_package :gcs-connector:jar:shaded: __default

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
