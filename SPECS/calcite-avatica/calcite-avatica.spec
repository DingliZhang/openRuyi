# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           calcite-avatica
Version:        1.30.0
Release:        %autorelease
Summary:        JDBC driver framework and metrics for Apache Calcite
License:        Apache-2.0
URL:            https://calcite.apache.org/avatica/
VCS:            git:https://github.com/apache/calcite-avatica.git
#!RemoteAsset:  sha256:e1af5a4a1118e8e374bb5ead7657a5357f1e35706b1d7ef991714c5486e6cbda
Source0:        https://codeload.github.com/apache/calcite-avatica/tar.gz/refs/tags/rel/avatica-%{version}#/calcite-avatica-rel-avatica-%{version}.tar.gz
#!RemoteAsset:  sha256:1bb37fe74f4b3f157ef5223ecbdd76c33dfc990b8a88e9ea0df9c493cfb8f09e
Source1:        https://maven.aliyun.com/repository/central/org/apache/calcite/avatica/avatica-metrics/%{version}/avatica-metrics-%{version}.pom
#!RemoteAsset:  sha256:42dbeeda3f0f3e6da3e26e8ea8e9716a3bf685c4298d6695c2a4d98ea0d1a4bb
Source2:        https://maven.aliyun.com/repository/central/org/apache/calcite/avatica/avatica-core/%{version}/avatica-core-%{version}.pom
#!RemoteAsset:  sha256:8427df4908c015fae5ad730b5c0ac96ff2b65351f8e9fdf9bf50568098c00a0d
Source3:        https://maven.aliyun.com/repository/central/org/apache/calcite/avatica/avatica-server/%{version}/avatica-server-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  protobuf-devel
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5)
BuildRequires:  mvn(org.eclipse.jetty:jetty-http)
BuildRequires:  mvn(org.eclipse.jetty:jetty-security)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util)
BuildRequires:  mvn(org.jooq:joou-java-6)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Avatica provides a framework for JDBC drivers, a remote client, the
wire protocol and the server and metrics interfaces used by Apache Calcite.

%prep
%autosetup -n %{name}-rel-avatica-%{version}
rm gradle/wrapper/gradle-wrapper.jar
cp -p %{SOURCE1} metrics/pom.xml
cp -p %{SOURCE2} core/pom.xml
cp -p %{SOURCE3} server/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.calcite.avatica</groupId>
  <artifactId>avatica-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>metrics</module>
    <module>core</module>
    <module>server</module>
  </modules>
</project>
EOF
%mvn_package :avatica-reactor __noinstall
# The Gradle implementation dependencies are needed to compile the client.
%pom_xpath_set "pom:dependency/pom:scope[.='runtime']" compile metrics core server
cp -a core/src/main/java-filtered/. core/src/main/java/
sed -i 's/[$]{avatica.release.version}/%{version}/g' \
    core/src/main/java/org/apache/calcite/avatica/util/FilteredConstants.java

%build -p
protoc -I core/src/main/protobuf --java_out=core/src/main/java core/src/main/protobuf/*.proto

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
