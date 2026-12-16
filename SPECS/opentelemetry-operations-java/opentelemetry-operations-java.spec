# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           opentelemetry-operations-java
Version:        0.33.0
Release:        %autorelease
Summary:        Google Cloud resource and metrics adapters for OpenTelemetry
License:        Apache-2.0
URL:            https://github.com/GoogleCloudPlatform/opentelemetry-operations-java
VCS:            git:https://github.com/GoogleCloudPlatform/opentelemetry-operations-java.git
#!RemoteAsset:  sha256:e2c541b2f683832aa8424be82348e9e65e645d274dd4dfb688346cedb619f400
Source0:        https://codeload.github.com/GoogleCloudPlatform/opentelemetry-operations-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:7ba5d1b370ff18aeab098c30969477458e8022801e4cf35c7e10ac971de76fd5
Source1:        https://maven.aliyun.com/repository/central/com/google/cloud/opentelemetry/detector-resources-support/%{version}/detector-resources-support-%{version}.pom
#!RemoteAsset:  sha256:afefd1b6681a2b41fc41c1b3fa6f469bc85460538d83efa4ced0661d6d16ce84
Source2:        https://maven.aliyun.com/repository/central/com/google/cloud/opentelemetry/shared-resourcemapping/%{version}/shared-resourcemapping-%{version}.pom
#!RemoteAsset:  sha256:c084d0c8571e2d1eb31b4147a7dce102d772b1b12115c9560568832c02b1ff86
Source3:        https://maven.aliyun.com/repository/central/com/google/cloud/opentelemetry/exporter-metrics/%{version}/exporter-metrics-%{version}.pom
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
BuildRequires:  mvn(com.google.cloud:google-cloud-core)
BuildRequires:  mvn(com.google.cloud:google-cloud-core-bom:pom:)
BuildRequires:  mvn(com.google.cloud:google-cloud-monitoring)
BuildRequires:  mvn(com.google.cloud:google-cloud-monitoring-bom:pom:)
BuildRequires:  mvn(io.opentelemetry.semconv:opentelemetry-semconv)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-bom:pom:)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-common)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-metrics)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
These modules detect Google Cloud resources, map their attributes to
monitored resources and export OpenTelemetry metrics to Cloud Monitoring.

%prep
%autosetup -n opentelemetry-operations-java-%{version}
cp -p %{SOURCE1} detectors/resources-support/pom.xml
cp -p %{SOURCE2} shared/resourcemapping/pom.xml
cp -p %{SOURCE3} exporters/metrics/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.google.cloud.opentelemetry</groupId>
  <artifactId>cloud-metrics-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>detectors/resources-support</module>
    <module>shared/resourcemapping</module>
    <module>exporters/metrics</module>
  </modules>
</project>
EOF
%mvn_package :cloud-metrics-reactor __noinstall
# The Gradle publication only lists the shaded resource mapper. Declare
# its source-level API dependencies before compiling the unshaded modules.
%pom_add_dep com.google.auto.value:auto-value-annotations shared/resourcemapping
%pom_add_dep io.opentelemetry:opentelemetry-api shared/resourcemapping
%pom_add_dep io.opentelemetry:opentelemetry-sdk-common shared/resourcemapping
%pom_add_dep io.opentelemetry.semconv:opentelemetry-semconv shared/resourcemapping
# The exporter uses the Cloud Core and Monitoring parts of libraries-bom.
%pom_change_dep com.google.cloud:libraries-bom com.google.cloud:google-cloud-monitoring-bom:any exporters/metrics
%pom_add_dep_mgmt com.google.cloud:google-cloud-core-bom:any:import exporters/metrics '<type>pom</type>'
%pom_xpath_set "pom:dependency[pom:artifactId='slf4j-api']/pom:version" 2 exporters/metrics
%pom_xpath_set "pom:dependencies/pom:dependency/pom:scope[.='runtime']" compile exporters/metrics
for part in shared/resourcemapping exporters/metrics; do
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
