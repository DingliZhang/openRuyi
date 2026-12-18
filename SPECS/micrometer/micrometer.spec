# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           micrometer
Version:        1.18.0
Release:        %autorelease
Summary:        Java instrumentation, observation and JVM metrics
License:        Apache-2.0
URL:            https://github.com/micrometer-metrics/micrometer
VCS:            git:https://github.com/micrometer-metrics/micrometer.git
#!RemoteAsset:  sha256:9aab718c3641c5d44b28ffc42c5561c5957cac8fa441805536208028dd2deeda
Source0:        https://codeload.github.com/micrometer-metrics/micrometer/tar.gz/refs/tags/v%{version}#/micrometer-v%{version}.tar.gz
#!RemoteAsset:  sha256:075b17cecd8bfc7d202a171766a1cebcae84f270cedd4c2166c45cabf30b2b9a
Source1:        https://maven.aliyun.com/repository/central/io/micrometer/micrometer-commons/%{version}/micrometer-commons-%{version}.pom
#!RemoteAsset:  sha256:78adb42c6e0bfadc1b1396c67efa4b4309e94e0e7c51b31a11de2bd8733c4e64
Source2:        https://maven.aliyun.com/repository/central/io/micrometer/micrometer-observation/%{version}/micrometer-observation-%{version}.pom
#!RemoteAsset:  sha256:65ac1214eba3f94f8ecb3648818d0451c5352ac21387b0e0859338e56cbd1084
Source3:        https://maven.aliyun.com/repository/central/io/micrometer/micrometer-core/%{version}/micrometer-core-%{version}.pom
#!RemoteAsset:  sha256:7f8868a7c788ac3e81157911d3a529d3b06a30e7820f9d6cc6573a3b0fb74fba
Source4:        https://maven.aliyun.com/repository/central/io/micrometer/micrometer-jakarta9/%{version}/micrometer-jakarta9-%{version}.pom
#!RemoteAsset:  sha256:310146ab73a54ee81527e3d6b968fdb9e97fdddcd2c5f5f46621f032385f7d52
Source5:        https://maven.aliyun.com/repository/central/io/micrometer/micrometer-bom/%{version}/micrometer-bom-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.micrometer:context-propagation)
BuildRequires:  mvn(jakarta.jms:jakarta.jms-api:3)
BuildRequires:  mvn(jakarta.mail:jakarta.mail-api)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(javax.cache:cache-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.aspectj:aspectjrt)
BuildRequires:  mvn(org.hdrhistogram:HdrHistogram)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.latencyutils:LatencyUtils)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Micrometer provides a metrics facade, observation API and common
instrumentation for Java applications, including observation context
propagation, aspects and JVM, cache, servlet and Dropwizard support.

%prep
%autosetup
cp -p %{SOURCE1} micrometer-commons/pom.xml
cp -p %{SOURCE2} micrometer-observation/pom.xml
cp -p %{SOURCE3} micrometer-core/pom.xml
cp -p %{SOURCE4} micrometer-jakarta9/pom.xml
mkdir -p micrometer-bom
cp -p %{SOURCE5} micrometer-bom/pom.xml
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
    <module>micrometer-jakarta9</module>
    <module>micrometer-bom</module>
  </modules>
</project>
EOF
%mvn_package :micrometer-reactor __noinstall

# Keep the public metrics API and the binders supported by the distribution.
core=micrometer-core/src/main/java/io/micrometer/core
rm "$core"/ipc/http/OkHttpSender.java
rm -r "$core"/instrument/kotlin
rm -r "$core"/instrument/binder/{grpc,httpcomponents,hystrix,jersey,jetty,jpa,kafka,logging,mongodb,netty4,okhttp3,tomcat}
rm "$core"/instrument/binder/db/{JooqExecuteListener,MetricsDSLContext}.java
rm "$core"/instrument/binder/cache/{EhCache2Metrics,HazelcastCacheMetrics,HazelcastIMapAdapter}.java

%pom_xpath_remove -r "pom:dependency[pom:optional='true' and not(pom:artifactId='aspectjrt' or pom:artifactId='context-propagation' or pom:artifactId='jsr305' or pom:artifactId='metrics-core' or pom:artifactId='guava' or pom:artifactId='caffeine' or pom:artifactId='cache-api' or pom:artifactId='jakarta.servlet-api' or pom:artifactId='jakarta.jms-api' or pom:artifactId='jakarta.mail-api')]"
%pom_change_dep jakarta.jms:jakarta.jms-api ::3 micrometer-jakarta9
%pom_add_dep org.latencyutils:LatencyUtils:any:provided micrometer-core
%pom_add_dep javax.servlet:javax.servlet-api:any:provided micrometer-core
%pom_add_dep org.slf4j:slf4j-api:any:provided micrometer-commons micrometer-core
# Gradle exposes histogram support at runtime but compiles against it too.
%pom_xpath_set "pom:dependency[pom:groupId='org.hdrhistogram' or pom:groupId='org.latencyutils']/pom:scope" compile micrometer-core

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
