# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           spring-ldap
Version:        4.2.1
Release:        %autorelease
Summary:        Spring LDAP, LDIF parsing and object directory mapping
License:        Apache-2.0
URL:            https://github.com/spring-projects/spring-ldap
VCS:            git:https://github.com/spring-projects/spring-ldap.git
#!RemoteAsset:  sha256:eb323e86120c28d98ea0e32bf3165a8478b0417449c543fe08348d4ebc529460
Source0:        https://codeload.github.com/spring-projects/spring-ldap/tar.gz/refs/tags/%{version}#/spring-ldap-%{version}.tar.gz
#!RemoteAsset:  sha256:bbbbce70db8b0164c57ea6f2ca02a173a0b8cc921fff99a58b44b8e9476c6328
Source1:        https://maven.aliyun.com/repository/central/org/springframework/ldap/spring-ldap-core/%{version}/spring-ldap-core-%{version}.pom
#!RemoteAsset:  sha256:913a6b437bda0bd35f8ec98ef32f2810d2233a917ecb4c06282bf2cefdc82d5c
Source2:        https://maven.aliyun.com/repository/central/org/springframework/ldap/spring-ldap-ldif-core/%{version}/spring-ldap-ldif-core-%{version}.pom
#!RemoteAsset:  sha256:be4ecc10b0537e1b3ecb54611d47fd64229af7382915937ff551fb0d371f4580
Source3:        https://maven.aliyun.com/repository/central/org/springframework/ldap/spring-ldap-odm/%{version}/spring-ldap-odm-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -Dmaven.compiler.parameters=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(commons-pool:commons-pool)
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(org.apache.commons:commons-pool2)
BuildRequires:  mvn(org.freemarker:freemarker)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.springframework:spring-beans)
BuildRequires:  mvn(org.springframework:spring-context)
BuildRequires:  mvn(org.springframework:spring-core) >= 7
BuildRequires:  mvn(org.springframework:spring-tx)

%description
Spring LDAP provides directory access and attribute mapping using JNDI.
It includes both connection pool adapters, LDIF import and export, and
tools for generating object mappings from LDAP schemas.

%prep
%autosetup
cp -p %{SOURCE1} core/pom.xml
cp -p %{SOURCE2} ldif/ldif-core/pom.xml
cp -p %{SOURCE3} odm/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.springframework.ldap</groupId>
  <artifactId>spring-ldap-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>core</module>
    <module>ldif/ldif-core</module>
    <module>odm</module>
  </modules>
</project>
EOF
%mvn_package :spring-ldap-reactor __noinstall
# The published Gradle metadata uses runtime scope for implementation dependencies.
%pom_xpath_set "pom:dependency/pom:scope[text()='runtime']" compile core ldif/ldif-core odm
%pom_change_dep org.slf4j:slf4j-api ::2 core ldif/ldif-core odm
%pom_add_dep commons-pool:commons-pool:any:provided core
%pom_add_dep org.apache.commons:commons-pool2:any:provided core

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt notice.txt

%changelog
%autochangelog
