# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           analyticsaccelerator-s3
Version:        1.3.1
Release:        %autorelease
Summary:        Optimized input streams for Amazon S3
License:        Apache-2.0
URL:            https://github.com/awslabs/analytics-accelerator-s3
VCS:            git:https://github.com/awslabs/analytics-accelerator-s3.git
#!RemoteAsset:  sha256:38b16aba8576e1fc5cf24eaaea2280313a8a422f68ecdcae140e7cbbc914fc84
Source0:        https://codeload.github.com/awslabs/analytics-accelerator-s3/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:42ea966c762dedca0d9c2c4a67ea097ee52e2117201e57e8912fa2febdd0380e
Source1:        https://maven.aliyun.com/repository/central/software/amazon/s3/analyticsaccelerator/analyticsaccelerator-s3/%{version}/analyticsaccelerator-s3-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(dev.failsafe:failsafe)
BuildRequires:  mvn(org.apache.parquet:parquet-format)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.projectlombok:lombok)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(software.amazon.awssdk:s3)

%description
The S3 Analytics Accelerator provides range reads, prefetching and
metadata-aware caching for analytics workloads on Amazon S3. It
includes the common, object client and input stream components.

%prep
%autosetup -n analytics-accelerator-s3-%{version}
# Build the three Java source sets against system libraries.
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/java
for module in common object-client input-stream; do
    cp -a "$module/src/main/java/." src/main/java/
done
# Distribution Parquet bindings use the original Thrift namespace.
sed -i 's/import shaded.parquet.org.apache.thrift/import org.apache.thrift/' \
    $(find src/main/java -name ParquetParser.java)
%pom_add_dep software.amazon.awssdk:s3
%pom_add_dep org.apache.parquet:parquet-format
%pom_add_dep org.apache.thrift:libthrift
%pom_add_dep dev.failsafe:failsafe
%pom_add_dep com.github.ben-manes.caffeine:caffeine
%pom_add_dep com.github.spotbugs:spotbugs-annotations::provided
%pom_add_dep com.google.code.findbugs:jsr305::provided
%pom_add_dep org.slf4j:slf4j-api
%pom_add_dep org.projectlombok:lombok::provided
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . '
  <configuration>
    <annotationProcessors>
      <annotationProcessor>lombok.launch.AnnotationProcessorHider$AnnotationProcessor</annotationProcessor>
    </annotationProcessors>
  </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE THIRD-PARTY-NOTICES

%changelog
%autochangelog
