# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           gcs-connector
Version:        4.0.12
Release:        %autorelease
Summary:        Google Cloud Storage connector for Hadoop
License:        Apache-2.0
URL:            https://github.com/GoogleCloudDataproc/hadoop-connectors
VCS:            git:https://github.com/GoogleCloudDataproc/hadoop-connectors.git
#!RemoteAsset:  sha256:5538ac676652cb6ab592de633cd0ab32add0286564ff6d7bc6682007f167f5c7
Source0:        https://codeload.github.com/GoogleCloudDataproc/hadoop-connectors/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.api-client:google-api-client-gson)
BuildRequires:  mvn(com.google.api.grpc:grpc-google-cloud-storage-v2)
BuildRequires:  mvn(com.google.api.grpc:proto-google-iam-v1)
BuildRequires:  mvn(com.google.api:gax-grpc)
BuildRequires:  mvn(com.google.auth:google-auth-library-oauth2-http)
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.cloud:google-cloud-core)
BuildRequires:  mvn(com.google.cloud:google-cloud-logging)
BuildRequires:  mvn(com.google.cloud:google-cloud-storage)
BuildRequires:  mvn(com.google.cloud:google-cloud-storage-bom:pom:)
BuildRequires:  mvn(com.google.cloud:google-cloud-storage-control)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.flogger:flogger)
BuildRequires:  mvn(com.google.flogger:flogger-system-backend)
BuildRequires:  mvn(com.google.flogger:google-extensions)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.http-client:google-http-client-gson)
BuildRequires:  mvn(com.google.oauth-client:google-oauth-client)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util)
BuildRequires:  mvn(io.grpc:grpc-alts)
BuildRequires:  mvn(io.grpc:grpc-api)
BuildRequires:  mvn(io.grpc:grpc-bom:pom:)
BuildRequires:  mvn(io.grpc:grpc-census)
BuildRequires:  mvn(io.grpc:grpc-context)
BuildRequires:  mvn(io.grpc:grpc-core)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.opencensus:opencensus-contrib-grpc-metrics)
BuildRequires:  mvn(io.opencensus:opencensus-exporter-stats-stackdriver)
BuildRequires:  mvn(io.opencensus:opencensus-impl)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-runtime)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)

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
# Cloud publishing and source checks do not participate in the RPM build.
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_xpath_remove "pom:compilerArgs[pom:arg='-Xplugin:ErrorProne']"
%pom_xpath_remove "pom:annotationProcessorPaths/pom:path[pom:artifactId='error_prone_core']"
# Use the packaged Storage BOM and individual Google Cloud libraries.
%pom_change_dep com.google.cloud:libraries-bom com.google.cloud:google-cloud-storage-bom:any
%pom_xpath_inject "pom:dependencies/pom:dependency[not(pom:version) and starts-with(pom:groupId,'com.google.') and not(starts-with(pom:artifactId,'google-cloud-storage'))]" '<version>any</version>' util util-hadoop gcsio gcs
%pom_change_dep io.grpc:grpc-netty-shaded io.grpc:grpc-netty gcsio
# Upstream lists grpc-testing under test dependencies without an explicit scope.
%pom_change_dep io.grpc:grpc-testing :::test gcsio
%mvn_package :gcs-connector:jar:shaded: __default

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
