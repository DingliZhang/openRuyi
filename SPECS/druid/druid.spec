# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global exhibitor_version 4.3.0

Name:           druid
Version:        0.17.1
Release:        %autorelease
Summary:        Apache Druid Java libraries and storage extensions
License:        Apache-2.0
URL:            https://druid.apache.org/
VCS:            git:https://github.com/apache/druid.git
#!RemoteAsset:  sha256:22ec4a5731c5550f6f383597edc7a4ca94ceea8329f06e2b5ee70c89e7230067
Source0:        https://codeload.github.com/apache/druid/tar.gz/refs/tags/druid-%{version}#/druid-%{version}.tar.gz
#!RemoteAsset:  sha256:add6bbab0cdcad5ea7aa0fa7b1a46a4016fb04c9ad13a34b7d33baabcd7a1804
Source1:        https://codeload.github.com/apache/curator/tar.gz/refs/tags/apache-curator-%{exhibitor_version}#/apache-curator-exhibitor-%{exhibitor_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -pl
BuildOption(build):  .,core,extendedset,hll,processing,cloud/aws-common,cloud/gcp-common,server,sql,extensions-core/druid-bloom-filter,extensions-core/mysql-metadata-storage,extensions-core/postgresql-metadata-storage,extensions-core/hdfs-storage

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-core)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-ec2)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-s3)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-smile)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-guava)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-joda)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-smile-provider)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-guice)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.api-client:google-api-client)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.http-client:google-http-client)
BuildRequires:  mvn(com.google.http-client:google-http-client-jackson2)
BuildRequires:  mvn(com.google.inject.extensions:guice-servlet)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(com.jayway.jsonpath:json-path)
BuildRequires:  mvn(com.lmax:disruptor)
BuildRequires:  mvn(com.mysql:mysql-connector-j)
BuildRequires:  mvn(com.ning:compress-lzf)
BuildRequires:  mvn(com.opencsv:opencsv)
BuildRequires:  mvn(com.sun.jersey.contribs:jersey-guice)
BuildRequires:  mvn(com.sun.jersey:jersey-core)
BuildRequires:  mvn(com.sun.jersey:jersey-server)
BuildRequires:  mvn(com.sun.jersey:jersey-servlet)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(commons-net:commons-net)
BuildRequires:  mvn(io.airlift:airline)
BuildRequires:  mvn(io.netty:netty)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(it.unimi.dsi:fastutil)
BuildRequires:  mvn(javax.el:javax.el-api:3)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(javax.validation:validation-api)
BuildRequires:  mvn(javax.ws.rs:jsr311-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(net.spy:spymemcached)
BuildRequires:  mvn(net.thisptr:jackson-jq)
BuildRequires:  mvn(org.antlr:antlr4-maven-plugin)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.calcite.avatica:avatica-core)
BuildRequires:  mvn(org.apache.calcite.avatica:avatica-metrics)
BuildRequires:  mvn(org.apache.calcite.avatica:avatica-server)
BuildRequires:  mvn(org.apache.calcite:calcite-core)
BuildRequires:  mvn(org.apache.calcite:calcite-linq4j)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-dbcp2)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.curator:curator-client)
BuildRequires:  mvn(org.apache.curator:curator-framework)
BuildRequires:  mvn(org.apache.curator:curator-recipes)
BuildRequires:  mvn(org.apache.curator:curator-x-discovery)
BuildRequires:  mvn(org.apache.datasketches:datasketches-java)
BuildRequires:  mvn(org.apache.datasketches:datasketches-memory-java17_25)
BuildRequires:  mvn(org.apache.derby:derby)
BuildRequires:  mvn(org.apache.derby:derbyclient)
BuildRequires:  mvn(org.apache.derby:derbynet)
BuildRequires:  mvn(org.apache.hadoop:hadoop-aws)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.hive:hive-storage-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-jul)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j-impl)
BuildRequires:  mvn(org.apache.maven.plugins:maven-install-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-impl)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.tomcat:tomcat-jasper-el:9)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache:apache:pom:21)
BuildRequires:  mvn(org.asynchttpclient:async-http-client)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.eclipse.aether:aether-api)
BuildRequires:  mvn(org.eclipse.jetty:jetty-client)
BuildRequires:  mvn(org.eclipse.jetty:jetty-http)
BuildRequires:  mvn(org.eclipse.jetty:jetty-io)
BuildRequires:  mvn(org.eclipse.jetty:jetty-proxy)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet)
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlets)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util)
BuildRequires:  mvn(org.gridkit.lab:jvm-attach-api)
BuildRequires:  mvn(org.hibernate.validator:hibernate-validator)
BuildRequires:  mvn(org.hyperic:sigar)
BuildRequires:  mvn(org.jdbi:jdbi)
BuildRequires:  mvn(org.lz4:lz4-java)
BuildRequires:  mvn(org.mozilla:rhino)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.postgresql:postgresql)
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap)
BuildRequires:  mvn(org.skife.config:config-magic)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.tukaani:xz)
Provides:       bundled(apache-curator-exhibitor) = %{exhibitor_version}

%patchlist
# Use the distribution Java APIs in Druid's backend libraries.
2000-use-system-libraries.patch
# Inherit the Calcite type-system defaults in Druid.
2001-druid-calcite-type-defaults.patch
# Keep request timeouts in milliseconds with AsyncHttpClient 3.
2002-keep-emitter-timeout-in-milliseconds.patch
# Adapt the JSON field extractor to jackson-jq 1.x.
2003-druid-jackson-jq-1.patch

%description
Apache Druid is an analytics database for interactive queries on large
data sets. This package provides the libraries required by Hive's Druid
storage handler, including its SQL backend, object storage integrations,
Bloom filters and relational metadata backends.

%prep
%autosetup -p1 -a1 -n druid-druid-%{version}

# Build the backend libraries consumed by Hive without the npm dashboard.
%pom_remove_dep :druid-console server

# Curator 5 dropped the Exhibitor ensemble provider. Build the last 4.x
# provider in a private namespace, using the installed Curator client.
curator=curator-apache-curator-%{exhibitor_version}
dest=server/src/main/java/org/apache/druid/curator/exhibitor
mkdir -p "$dest"
cp "$curator"/curator-client/src/main/java/org/apache/curator/ensemble/exhibitor/*.java "$dest/"
sed -i 's/org.apache.curator.ensemble.exhibitor/org.apache.druid.curator.exhibitor/g' "$dest"/*.java
cp -p "$curator/NOTICE" curator-NOTICE

# Use the release archive and the packaged Apache license bundle.
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :forbiddenapis
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :git-commit-id-plugin
%pom_remove_plugin :dependency-check-maven
%pom_xpath_remove pom:manifestEntries
%pom_xpath_set pom:resourceBundles/pom:resourceBundle org.apache:apache-jar-resource-bundle:1.8

# SIGAR already installs the matching platform library on java.library.path.
# Druid's normal loader uses it when there is no native copy inside the JAR.
%pom_remove_dep :sigar-dist core
%pom_remove_plugin :maven-dependency-plugin core

# Guice includes the multibindings API in the core JAR since version 4.2.
# These modules already declare com.google.inject:guice in the same scope.
%pom_remove_dep :guice-multibindings core server sql extensions-core/{hdfs-storage,mysql-metadata-storage,postgresql-metadata-storage}

# Use the system Maven Resolver implementation and current JDBC coordinates.
%pom_change_dep io.tesla.aether:tesla-aether org.apache.maven.resolver:maven-resolver-impl:any server
%pom_change_dep mysql:mysql-connector-java com.mysql:mysql-connector-j:any extensions-core/mysql-metadata-storage
%pom_change_dep org.hibernate:hibernate-validator org.hibernate.validator:hibernate-validator:any core server
%pom_change_dep org.glassfish:javax.el org.apache.tomcat:tomcat-jasper-el:9 core
%pom_xpath_set "pom:dependency[pom:artifactId='javax.el-api']/pom:version" 3
%pom_change_dep :datasketches-memory :datasketches-memory-java17_25:any -r
# ZstdInputStream comes directly from the installed zstd-jni.
%pom_xpath_set "pom:dependency[pom:artifactId='zstd-jni']/pom:scope" compile core

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE curator-NOTICE

%changelog
%autochangelog
