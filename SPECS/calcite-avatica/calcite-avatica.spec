# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           calcite-avatica
Version:        1.23.0
Release:        %autorelease
Summary:        JDBC driver framework and metrics for Apache Calcite
License:        Apache-2.0
URL:            https://calcite.apache.org/avatica/
VCS:            git:https://github.com/apache/calcite-avatica.git
#!RemoteAsset:  sha256:f1b07ad26796f39ede9c68af3c083dbeab55406ccf6b5d20a6c1e3e676a23c6a
Source0:        https://codeload.github.com/apache/calcite-avatica/tar.gz/refs/tags/rel/avatica-%{version}#/calcite-avatica-rel-avatica-%{version}.tar.gz
#!RemoteAsset:  sha256:88a549d19d0ce736b197e66ea5508d0de64ca6c5c3ea8608bcc2258cff381636
Source1:        https://maven.aliyun.com/repository/central/org/apache/calcite/avatica/avatica-metrics/%{version}/avatica-metrics-%{version}.pom
#!RemoteAsset:  sha256:2b59174946587d18ddddb01c4d7a148d52a7e3eca67e3fcba44bf5ede2e869ce
Source2:        https://maven.aliyun.com/repository/central/org/apache/calcite/avatica/avatica-core/%{version}/avatica-core-%{version}.pom
#!RemoteAsset:  sha256:1af7749bf92eef52b6e9a4358cf24a2ca53d38b1dee8646ab4139070e6100f07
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
