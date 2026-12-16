# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hive_version 4.2.1

Name:           apache-orc
Version:        2.2.2
Release:        %autorelease
Summary:        Java libraries for Apache ORC columnar storage
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://orc.apache.org/
VCS:            git:https://github.com/apache/orc.git
#!RemoteAsset:  sha256:ff952b23f0a7078153ce56ef1f3fa47fefa2bbcb17a2cf305cc36fad6b0a6316
Source0:        https://codeload.github.com/apache/orc/tar.gz/refs/tags/v%{version}#/orc-v%{version}.tar.gz
#!RemoteAsset:  sha256:cdf0bf8e8c9ac056d18d6bd30e90610ce5b46d94a1a82f95061e1bb6e3434471
Source1:        https://archive.apache.org/dist/hive/hive-%{hive_version}/apache-hive-%{hive_version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.aayushatharva.brotli4j:brotli4j)
BuildRequires:  mvn(com.esotericsoftware:kryo-shaded)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(com.opencsv:opencsv)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(io.airlift:aircompressor)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-runtime)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.orc:orc-format)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.apache:apache:pom:27)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.locationtech.jts:jts-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.threeten:threeten-extra)
BuildRequires:  tar

Requires:       mvn(org.apache.orc:orc-format::shaded-protobuf:)

%description
Apache ORC provides columnar file readers, writers, predicate pushdown
and compression for data processing. This package includes the Java core,
Hadoop shims, MapReduce integration and Java tools.

%global orc_version %{version}

%package -n hive-storage-api
Version:        %{hive_version}
Summary:        Column vector and predicate interfaces for Apache Hive
License:        Apache-2.0
URL:            https://hive.apache.org/

# VectorizedRowBatch implements Hadoop Writable, marked provided upstream.
Requires:       mvn(org.apache.hadoop:hadoop-common)

%description -n hive-storage-api
Hive Storage API supplies shared column vectors, decimal types and
search arguments for Hive and ORC readers and writers.

%prep
%autosetup -n orc-%{orc_version}/java
cp ../README.md ../LICENSE ../NOTICE .

# Hive needs ORC to build its query engine. Its independent storage API
# can compile first without the engine or any of the other Hive modules.
tar -xf %{SOURCE1} --strip-components=1 apache-hive-%{hive_version}-src/storage-api
%pom_xpath_inject pom:modules '<module>storage-api</module>'
%pom_xpath_inject pom:parent '<relativePath/>' storage-api
%pom_xpath_set pom:properties/pom:storage-api.version %{hive_version}
%pom_xpath_remove pom:dependencyManagement storage-api
%pom_remove_plugin :maven-checkstyle-plugin storage-api
%pom_remove_plugin :apache-rat-plugin storage-api
%pom_remove_plugin :maven-surefire-plugin storage-api
%mvn_package org.apache.hive:hive-storage-api storage-api

%pom_disable_module examples
%pom_xpath_remove pom:repositories
%pom_xpath_remove pom:profiles . shims core mapreduce tools storage-api
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']" shims core mapreduce tools storage-api
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"
%pom_xpath_set pom:properties/pom:protobuf.version 3.25.5
%pom_xpath_set pom:properties/pom:slf4j.version 2
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-antrun-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-project-info-reports-plugin
%pom_remove_plugin :reproducible-build-maven-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :maven-dependency-plugin shims core mapreduce tools
%pom_remove_plugin :build-helper-maven-plugin shims core tools

# Hadoop Common is a provided dependency. Make the storage API imports
# explicit for both the standalone library and the relocated Flink classes.
%pom_add_dep com.fasterxml.jackson.core:jackson-core:any:compile storage-api core
%pom_add_dep com.fasterxml.jackson.core:jackson-databind:any:compile storage-api core
%pom_add_dep org.apache.commons:commons-lang3:any:compile storage-api core

# The embedding application supplies the SLF4J backend.
%pom_remove_dep org.slf4j:slf4j-simple tools

# MapReduce has no Protobuf references. Use the regular tools and MapReduce
# JARs, and link both Core variants to the relocated runtime in orc-format.
%pom_remove_plugin :maven-shade-plugin tools mapreduce
%pom_xpath_set "pom:execution[pom:id='shaded-protobuf']//pom:include" org.apache.orc:orc-core
%pom_xpath_remove "pom:execution[pom:id='nohive']//pom:include[.='com.google.protobuf:protobuf-java']"
%pom_xpath_inject "pom:execution[pom:goals/pom:goal='shade']/pom:configuration" '<createDependencyReducedPom>false</createDependencyReducedPom>'
%mvn_package :orc-core:jar:shaded-protobuf: __default
%mvn_package :orc-core:jar:nohive: __default
cp storage-api/LICENSE LICENSE-hive-storage-api
cp storage-api/NOTICE NOTICE-hive-storage-api

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE LICENSE-hive-storage-api NOTICE-hive-storage-api

%files -n hive-storage-api -f .mfiles-storage-api
%license storage-api/LICENSE storage-api/NOTICE

%changelog
%autochangelog
