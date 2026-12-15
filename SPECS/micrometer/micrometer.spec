# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           micrometer
Version:        1.13.15
Release:        %autorelease
Summary:        Java instrumentation, observation and JVM metrics
License:        Apache-2.0
URL:            https://github.com/micrometer-metrics/micrometer
VCS:            git:https://github.com/micrometer-metrics/micrometer.git
#!RemoteAsset:  sha256:083770c904c9591d3692775513186adbc4ec1e80317e738202de4305407f7d5d
Source0:        https://codeload.github.com/micrometer-metrics/micrometer/tar.gz/refs/tags/v%{version}#/micrometer-v%{version}.tar.gz
#!RemoteAsset:  sha256:5afe89f3a91e0ebceb9ebce5585fba31de9c9d6d9a2aa3ba662d223514c402a7
Source1:        https://maven.aliyun.com/repository/central/io/micrometer/micrometer-commons/%{version}/micrometer-commons-%{version}.pom
#!RemoteAsset:  sha256:7646f0418a08aefd6ab97ccb060d6c72e9602d74dd62136c73b538667756f643
Source2:        https://maven.aliyun.com/repository/central/io/micrometer/micrometer-observation/%{version}/micrometer-observation-%{version}.pom
#!RemoteAsset:  sha256:1b4efce57f4aa80c1cb57b89c82d8844a7c4bf78fecfa590207bd6f626745e45
Source3:        https://maven.aliyun.com/repository/central/io/micrometer/micrometer-core/%{version}/micrometer-core-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(javax.cache:cache-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.hdrhistogram:HdrHistogram)
BuildRequires:  mvn(org.latencyutils:LatencyUtils)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Micrometer provides a metrics facade, observation API and common
instrumentation
for Java applications. This build includes JVM, system, executor, connection
pool, cache, servlet and Dropwizard support.

%prep
%autosetup
cp -p %{SOURCE1} micrometer-commons/pom.xml
cp -p %{SOURCE2} micrometer-observation/pom.xml
cp -p %{SOURCE3} micrometer-core/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.micrometer</groupId>
  <artifactId>micrometer-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>micrometer-commons</module>
    <module>micrometer-observation</module>
    <module>micrometer-core</module>
  </modules>
</project>
EOF
%mvn_package :micrometer-reactor __noinstall

# Keep the public metrics API and the binders supported by the distribution.
common=micrometer-commons/src/main/java/io/micrometer/common
obs=micrometer-observation/src/main/java/io/micrometer/observation
core=micrometer-core/src/main/java/io/micrometer/core
rm "$common"/annotation/AnnotationHandler.java
rm -r "$obs"/{aop,contextpropagation}
rm micrometer-observation/src/main/resources/META-INF/services/io.micrometer.context.ThreadLocalAccessor
sed -i '/^import .*ObservationThreadLocalAccessor;/d' "$obs"/{Null,Simple}Observation.java
rm "$core"/ipc/http/OkHttpSender.java
rm -r "$core"/aop "$core"/instrument/kotlin
rm -r "$core"/instrument/binder/{grpc,httpcomponents,hystrix,jersey,jetty,jpa,kafka,logging,mongodb,netty4,okhttp3,tomcat}
rm "$core"/instrument/binder/db/{JooqExecuteListener,MetricsDSLContext}.java
rm "$core"/instrument/binder/cache/{EhCache2Metrics,HazelcastCacheMetrics,HazelcastIMapAdapter}.java

%pom_xpath_remove -r "pom:dependency[pom:optional='true' and not(pom:artifactId='jsr305' or pom:artifactId='metrics-core' or pom:artifactId='guava' or pom:artifactId='caffeine' or pom:artifactId='cache-api' or pom:artifactId='jakarta.servlet-api')]"
%pom_add_dep javax.servlet:javax.servlet-api:any:provided micrometer-core
%pom_add_dep org.slf4j:slf4j-api:any:provided micrometer-commons micrometer-core
# Gradle exposes histogram support at runtime but compiles against it too.
%pom_xpath_set "pom:dependency[pom:groupId='org.hdrhistogram' or pom:groupId='org.latencyutils']/pom:scope" compile micrometer-core

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
