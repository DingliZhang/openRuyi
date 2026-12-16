# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hikaricp
Version:        4.0.3
Release:        %autorelease
Summary:        JDBC connection pool for Java
License:        Apache-2.0
URL:            https://github.com/brettwooldridge/HikariCP
VCS:            git:https://github.com/brettwooldridge/HikariCP.git
#!RemoteAsset:  sha256:76168b155c857483ddfdd768d033ff7d203d42de692bb755ad1efa3804eff6bb
Source0:        https://codeload.github.com/brettwooldridge/HikariCP/tar.gz/refs/tags/HikariCP-%{version}#/HikariCP-HikariCP-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Build HikariCP without the Micrometer integration.
Patch0:         2000-omit-micrometer-registry.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-healthchecks)
BuildRequires:  mvn(io.prometheus:simpleclient)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
HikariCP manages pools of JDBC connections with configurable timeouts,
connection validation and metrics integrations for Dropwizard and Prometheus.

%prep
%autosetup -n HikariCP-HikariCP-%{version} -p1
%pom_remove_plugin :maven-toolchains-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :docker-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-failsafe-plugin

# Omit the optional Hibernate and Micrometer adapters.
%pom_remove_dep org.hibernate:hibernate-core
%pom_remove_dep io.micrometer:micrometer-core
rm -r src/main/java/com/zaxxer/hikari/{hibernate,metrics/micrometer}
sed -i -e '/hibernate\|micrometer/d' \
    -e 's/static metrics.core;/static com.codahale.metrics;/' \
    -e 's/static metrics.healthchecks;/static com.codahale.metrics.health;/' \
    src/main/java11/module-info.java
sed -i -e '/com.zaxxer.hikari.hibernate,/d' \
    -e 's/io.micrometer.core.instrument;resolution/io.prometheus.client;resolution/' \
    -e '/org.hibernate.*;resolution/d' \
    -e 's/org.slf4j;version="\[1.6,2)",/org.slf4j;version="[1.6,2)"/' pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
