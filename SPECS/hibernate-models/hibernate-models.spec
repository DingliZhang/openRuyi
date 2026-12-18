# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hibernate-models
Version:        1.1.2
Release:        %autorelease
Summary:        Metadata model for Java classes and annotations
License:        Apache-2.0
URL:            https://github.com/hibernate/hibernate-models
VCS:            git:https://github.com/hibernate/hibernate-models.git
#!RemoteAsset:  sha256:9af3b4a1e5b4848e482557ec80d892c7b937be28ff0b5715f5ba9022f4b126cc
Source0:        https://codeload.github.com/hibernate/hibernate-models/tar.gz/refs/tags/%{version}#/hibernate-models-%{version}.tar.gz
#!RemoteAsset:  sha256:8a8be4db17088fefd00bc8f91f06de442ba47ba2761ab0c5a3a8d900cbd3c180
Source1:        https://maven.aliyun.com/repository/central/org/hibernate/models/hibernate-models/%{version}/hibernate-models-%{version}.pom
#!RemoteAsset:  sha256:bc12cc59bff1e93f30e6c37d9adb0e97a0b5cb0320da9489bbb28eb754947f68
Source2:        https://maven.aliyun.com/repository/central/org/hibernate/models/hibernate-models-jandex/%{version}/hibernate-models-jandex-%{version}.pom
#!RemoteAsset:  sha256:44c746c784848b15d96a4c96a61ce72cd5afa44b9617d905f4e16d5d840fd3d2
Source3:        https://maven.aliyun.com/repository/central/org/hibernate/models/hibernate-models-bytebuddy/%{version}/hibernate-models-bytebuddy-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.smallrye:jandex)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)

%description
Hibernate Models describes Java types, members and annotations independently
of the source of their metadata. It includes support for reflection, Jandex
indexes and Byte Buddy type descriptions.

%prep
%autosetup
cp -p %{SOURCE1} hibernate-models/pom.xml
cp -p %{SOURCE2} hibernate-models-jandex/pom.xml
cp -p %{SOURCE3} hibernate-models-bytebuddy/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.hibernate.models</groupId>
  <artifactId>hibernate-models-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>hibernate-models</module>
    <module>hibernate-models-jandex</module>
    <module>hibernate-models-bytebuddy</module>
  </modules>
</project>
EOF
%mvn_package :hibernate-models-reactor __noinstall
# Gradle exports implementation dependencies with runtime scope.
%pom_xpath_set "pom:dependency/pom:scope[text()='runtime']" compile \
    hibernate-models hibernate-models-jandex hibernate-models-bytebuddy

%files -f .mfiles
%doc README.adoc
%license LICENSE

%changelog
%autochangelog
