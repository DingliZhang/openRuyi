# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           opencensus-java-stackdriver
Version:        0.31.1
Release:        %autorelease
Summary:        OpenCensus exporter for Google Cloud Monitoring
License:        Apache-2.0
URL:            https://github.com/census-instrumentation/opencensus-java
VCS:            git:https://github.com/census-instrumentation/opencensus-java.git
#!RemoteAsset:  sha256:d49942222b452ae295291ae95a084240045b8c84222c8a0ee68800ae15a1e9a3
Source0:        https://codeload.github.com/census-instrumentation/opencensus-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:954228493d71708952cb9b0add71f856d43d9223cc864ec6963e721e370c4e84
Source1:        https://maven.aliyun.com/repository/central/io/opencensus/opencensus-contrib-exemplar-util/%{version}/opencensus-contrib-exemplar-util-%{version}.pom
#!RemoteAsset:  sha256:72d0671b7b37483d82c475fa4f92e77edba163e68e2b3f142e8e8aa99b684635
Source2:        https://maven.aliyun.com/repository/central/io/opencensus/opencensus-contrib-resource-util/%{version}/opencensus-contrib-resource-util-%{version}.pom
#!RemoteAsset:  sha256:a6d3195fba666f6278f1fd71d66c0ae1150ebd2dcf4fa15e203a52cceccf2a64
Source3:        https://maven.aliyun.com/repository/central/io/opencensus/opencensus-exporter-metrics-util/%{version}/opencensus-exporter-metrics-util-%{version}.pom
#!RemoteAsset:  sha256:2a8480c52f186e6d6cb2aeea2626f271c7330138ab16daed6d3ce157c1f956b7
Source4:        https://maven.aliyun.com/repository/central/io/opencensus/opencensus-exporter-stats-stackdriver/%{version}/opencensus-exporter-stats-stackdriver-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.auth:google-auth-library-credentials)
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.cloud:google-cloud-core)
BuildRequires:  mvn(com.google.cloud:google-cloud-monitoring)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(io.grpc:grpc-auth)
BuildRequires:  mvn(io.grpc:grpc-core)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.opencensus:opencensus-api)

%description
The Stackdriver exporter sends OpenCensus statistics to Google Cloud
Monitoring using metric conversion, exemplar and resource utilities.

%prep
%autosetup -n opencensus-java-%{version}
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.opencensus</groupId>
  <artifactId>opencensus-java-stackdriver-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>contrib/exemplar_util</module>
    <module>contrib/resource_util</module>
    <module>exporters/metrics/util</module>
    <module>exporters/stats/stackdriver</module>
  </modules>
</project>
EOF
%mvn_package :opencensus-java-stackdriver-reactor __noinstall
# The monitoring client depends on gRPC and the OpenCensus API. Use
# those installed modules and build only their downstream exporter here.
cp -p %{SOURCE1} contrib/exemplar_util/pom.xml
cp -p %{SOURCE2} contrib/resource_util/pom.xml
cp -p %{SOURCE3} exporters/metrics/util/pom.xml
cp -p %{SOURCE4} exporters/stats/stackdriver/pom.xml
# Declare the JSR 305 annotations used by the two utility modules.
%pom_add_dep com.google.code.findbugs:jsr305:any:provided contrib/exemplar_util exporters/metrics/util
%pom_add_dep com.google.cloud:google-cloud-core exporters/stats/stackdriver
%pom_change_dep io.grpc:grpc-netty-shaded io.grpc:grpc-netty exporters/stats/stackdriver
for part in contrib/exemplar_util exporters/metrics/util exporters/stats/stackdriver; do
    %pom_add_dep com.google.auto.value:auto-value-annotations:any:provided "$part"
    %pom_add_dep com.google.auto.value:auto-value:any:provided "$part"
    %pom_add_plugin :maven-compiler-plugin "$part" '
      <configuration>
        <annotationProcessors>
          <annotationProcessor>com.google.auto.value.processor.AutoValueProcessor</annotationProcessor>
        </annotationProcessors>
      </configuration>'
done

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
