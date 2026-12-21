# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hibernate-models
Version:        1.3.5
Release:        %autorelease
Summary:        Metadata model for Java classes and annotations
License:        Apache-2.0
URL:            https://github.com/hibernate/hibernate-models
VCS:            git:https://github.com/hibernate/hibernate-models.git
#!RemoteAsset:  sha256:d520f6730bb5b90bd2ff02d5085514d341c9057557dbdf49fcc146b9e61ca996
Source0:        https://codeload.github.com/hibernate/hibernate-models/tar.gz/refs/tags/%{version}#/hibernate-models-%{version}.tar.gz
#!RemoteAsset:  sha256:f1033d3ffb77450f9b9ac51c864305ae1d36ba73823cecbf34a236a42d076c19
Source1:        https://maven.aliyun.com/repository/central/org/hibernate/models/hibernate-models/%{version}/hibernate-models-%{version}.pom
#!RemoteAsset:  sha256:6cf8eb31ed5f7b6cd44806d670ac72b9afef55bb8f059d2e3604b5e4e619c496
Source2:        https://maven.aliyun.com/repository/central/org/hibernate/models/hibernate-models-jandex/%{version}/hibernate-models-jandex-%{version}.pom
#!RemoteAsset:  sha256:fad0726d3ac0e1d34374083d9d5821e6ed479218557f5cbc7ce2d9e144791882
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
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)

%description
Hibernate Models describes Java types, members and annotations independently
of the source of their metadata. It includes support for reflection, Jandex
indexes and Byte Buddy type descriptions.

%prep
%autosetup
cp -p %{SOURCE1} hibernate-models/pom.xml
%pom_change_dep jakarta.annotation:jakarta.annotation-api ::3 hibernate-models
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
