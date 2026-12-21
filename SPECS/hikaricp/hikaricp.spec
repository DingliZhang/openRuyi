# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hikaricp
Version:        7.1.0
Release:        %autorelease
Summary:        JDBC connection pool for Java
License:        Apache-2.0
URL:            https://github.com/brettwooldridge/HikariCP
VCS:            git:https://github.com/brettwooldridge/HikariCP.git
#!RemoteAsset:  sha256:d1430a1ee7e90c112ad750709baa62f02817de5f3fa3aa80ce927f3086a5e424
Source0:        https://codeload.github.com/brettwooldridge/HikariCP/tar.gz/refs/tags/HikariCP-%{version}#/HikariCP-HikariCP-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven


BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-healthchecks)
BuildRequires:  mvn(io.dropwizard.metrics5:metrics-core)
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(io.prometheus:simpleclient)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
HikariCP manages pools of JDBC connections with configurable timeouts,
connection validation and metrics integrations for Dropwizard and Prometheus.

%prep
%autosetup -n HikariCP-HikariCP-%{version}
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :docker-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-failsafe-plugin
%pom_remove_plugin :maven-javadoc-plugin
# Javassist copies invokedynamic bootstrap methods via the default class
# pool. Register the generated proxy classes in that same pool.
sed -i 's/classPool = new ClassPool();/classPool = ClassPool.getDefault();/' \
    src/main/java/com/zaxxer/hikari/util/JavassistProxyFactory.java

# HikariCP's legacy provider targets Hibernate 5. The ORM source package
# ships the supported integration as hibernate-hikaricp and requires HikariCP.
%pom_remove_dep org.hibernate:hibernate-core
rm -r src/main/java/com/zaxxer/hikari/hibernate
%pom_xpath_set pom:properties/pom:slf4j.version 2
sed -i -e '/hibernate/d' \
    -e 's/static metrics.core;/static com.codahale.metrics;/' \
    -e 's/static metrics.healthchecks;/static com.codahale.metrics.health;/' \
    src/main/java/module-info.java
sed -i -e '/com.zaxxer.hikari.hibernate,/d' \
    -e '/org.hibernate.*;resolution/d' \
    -e 's/org.slf4j;version="\[1.6,2)",/org.slf4j;version="[2,3)"/' pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
