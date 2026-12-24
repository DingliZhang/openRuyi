# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global sketches_version 2.0.0
%global pig_version 0.16.0
%global parquet_pig_version 1.15.2
%global hive_home %{_libexecdir}/hive
# The shaded query engine embeds the target architecture's zstd JNI library.
%global debug_package %{nil}

Name:           hive
Version:        4.2.1
Release:        %autorelease
Summary:        SQL data warehouse for distributed storage
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://hive.apache.org/
VCS:            git:https://github.com/apache/hive.git
#!RemoteAsset:  sha256:cdf0bf8e8c9ac056d18d6bd30e90610ce5b46d94a1a82f95061e1bb6e3434471
Source0:        https://archive.apache.org/dist/hive/hive-%{version}/apache-hive-%{version}-src.tar.gz
Source1:        hive-launcher
#!RemoteAsset:  sha256:49aa13e886e9f07b8dab9ea93209fe051d7f5f2d2890e5c535a413d926d0a8e1
Source2:        https://codeload.github.com/apache/datasketches-hive/tar.gz/refs/tags/%{sketches_version}#/datasketches-hive-%{sketches_version}.tar.gz
#!RemoteAsset:  sha256:ee01f779ad22f68304b4ea9223f8d394e3393398612768ba743add4ee63988d6
Source3:        https://codeload.github.com/apache/pig/tar.gz/refs/tags/release-%{pig_version}#/pig-%{pig_version}.tar.gz
# The Parquet project removed the Pig storage adapter after this release.
#!RemoteAsset:  sha256:2880d7f532bd53d6780ec82e9df8f34edc9acfd95eb725747bd8205909517641
Source4:        https://codeload.github.com/apache/parquet-java/tar.gz/refs/tags/apache-parquet-%{parquet_pig_version}#/apache-parquet-%{parquet_pig_version}.tar.gz
Source5:        pig-pom.xml
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Pdist
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true

BuildRequires:  grpc-java-compiler
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  protobuf-25-compiler
BuildRequires:  mvn(ant-contrib:ant-contrib)
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.amazonaws.secretsmanager:aws-secretsmanager-caching-java)
BuildRequires:  mvn(com.carrotsearch:hppc)
BuildRequires:  mvn(com.cronutils:cron-utils)
BuildRequires:  mvn(com.esotericsoftware.kryo:kryo5)
BuildRequires:  mvn(com.esotericsoftware:kryo)
BuildRequires:  mvn(com.esri.geometry:esri-geometry-api)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-smile)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:2.16.1)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.github.joshelser:dropwizard-metrics-hadoop-metrics2-reporter)
BuildRequires:  mvn(com.github.os72:protoc-jar-maven-plugin)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.flatbuffers:flatbuffers-java)
BuildRequires:  mvn(com.google.guava:failureaccess)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(com.jayway.jsonpath:json-path)
BuildRequires:  mvn(com.lmax:disruptor)
BuildRequires:  mvn(com.microsoft.sqlserver:mssql-jdbc)
BuildRequires:  mvn(com.mysql:mysql-connector-j)
BuildRequires:  mvn(com.nimbusds:nimbus-jose-jwt)
BuildRequires:  mvn(com.nimbusds:oauth2-oidc-sdk)
BuildRequires:  mvn(com.opencsv:opencsv)
BuildRequires:  mvn(com.sun.jersey.contribs:jersey-multipart)
BuildRequires:  mvn(com.sun.jersey:jersey-client)
BuildRequires:  mvn(com.sun.jersey:jersey-core)
BuildRequires:  mvn(com.sun.jersey:jersey-json)
BuildRequires:  mvn(com.sun.jersey:jersey-server)
BuildRequires:  mvn(com.sun.jersey:jersey-servlet)
BuildRequires:  mvn(com.tdunning:json)
BuildRequires:  mvn(com.zaxxer:HikariCP)
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-configuration:commons-configuration)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(dk.brics:automaton)
BuildRequires:  mvn(info.picocli:picocli)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core:3.1.0)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-json:3.1.0)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-jvm:3.1.0)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-api)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-impl)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-jackson)
BuildRequires:  mvn(io.netty:netty)
BuildRequires:  mvn(io.netty:netty-all)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-common)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-logging)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-otlp)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-extension-autoconfigure)
BuildRequires:  mvn(jakarta.el:jakarta.el-api:3)
BuildRequires:  mvn(jakarta.jms:jakarta.jms-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(javax.validation:validation-api)
BuildRequires:  mvn(javax.ws.rs:javax.ws.rs-api)
BuildRequires:  mvn(javolution:javolution)
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(net.sf.jpam:jpam)
BuildRequires:  mvn(net.sf.supercsv:super-csv)
BuildRequires:  mvn(org.antlr:ST4)
BuildRequires:  mvn(org.antlr:antlr-complete)
BuildRequires:  mvn(org.antlr:antlr-runtime)
BuildRequires:  mvn(org.antlr:antlr3-maven-plugin)
BuildRequires:  mvn(org.antlr:antlr4-maven-plugin)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.accumulo:accumulo-core)
BuildRequires:  mvn(org.apache.accumulo:accumulo-fate)
BuildRequires:  mvn(org.apache.accumulo:accumulo-start)
BuildRequires:  mvn(org.apache.accumulo:accumulo-trace)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.atlas:atlas-client-common)
BuildRequires:  mvn(org.apache.atlas:atlas-client-v2)
BuildRequires:  mvn(org.apache.atlas:atlas-intg)
BuildRequires:  mvn(org.apache.avro:avro)
BuildRequires:  mvn(org.apache.avro:avro-mapred)
BuildRequires:  mvn(org.apache.avro:avro-maven-plugin)
BuildRequires:  mvn(org.apache.avro:trevni-avro)
BuildRequires:  mvn(org.apache.avro:trevni-core)
BuildRequires:  mvn(org.apache.calcite:calcite-core) >= 1.42
BuildRequires:  mvn(org.apache.calcite:calcite-druid)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-dbcp2)
BuildRequires:  mvn(org.apache.commons:commons-exec)
BuildRequires:  mvn(org.apache.commons:commons-jexl3)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.curator:apache-curator:pom:)
BuildRequires:  mvn(org.apache.curator:curator-client)
BuildRequires:  mvn(org.apache.curator:curator-framework)
BuildRequires:  mvn(org.apache.curator:curator-recipes)
BuildRequires:  mvn(org.apache.datasketches:datasketches-java)
BuildRequires:  mvn(org.apache.derby:derby)
BuildRequires:  mvn(org.apache.druid.extensions:druid-bloom-filter)
BuildRequires:  mvn(org.apache.druid.extensions:druid-hdfs-storage)
BuildRequires:  mvn(org.apache.druid.extensions:mysql-metadata-storage)
BuildRequires:  mvn(org.apache.druid.extensions:postgresql-metadata-storage)
BuildRequires:  mvn(org.apache.druid:druid-processing)
BuildRequires:  mvn(org.apache.druid:druid-server)
BuildRequires:  mvn(org.apache.hadoop:hadoop-annotations)
BuildRequires:  mvn(org.apache.hadoop:hadoop-archives)
BuildRequires:  mvn(org.apache.hadoop:hadoop-auth)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-distcp)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-jobclient)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-jobclient::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-registry)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-server-resourcemanager)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-server-tests::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-services-core)
BuildRequires:  mvn(org.apache.hbase:hbase-client)
BuildRequires:  mvn(org.apache.hbase:hbase-common)
BuildRequires:  mvn(org.apache.hbase:hbase-hadoop-compat)
BuildRequires:  mvn(org.apache.hbase:hbase-mapreduce)
BuildRequires:  mvn(org.apache.hbase:hbase-server)
BuildRequires:  mvn(org.apache.hive:hive-storage-api)
BuildRequires:  mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5-h2)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.iceberg:iceberg-api)
BuildRequires:  mvn(org.apache.iceberg:iceberg-bundled-guava)
BuildRequires:  mvn(org.apache.iceberg:iceberg-common)
BuildRequires:  mvn(org.apache.iceberg:iceberg-core)
BuildRequires:  mvn(org.apache.iceberg:iceberg-data)
BuildRequires:  mvn(org.apache.iceberg:iceberg-orc)
BuildRequires:  mvn(org.apache.iceberg:iceberg-parquet)
BuildRequires:  mvn(org.apache.ivy:ivy)
BuildRequires:  mvn(org.apache.kafka:kafka-clients)
BuildRequires:  mvn(org.apache.kudu:kudu-client)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j-impl)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-transform-maven-shade-plugin-extensions)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-web)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jxr-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.orc:orc-core)
BuildRequires:  mvn(org.apache.orc:orc-mapreduce)
BuildRequires:  mvn(org.apache.orc:orc-tools)
BuildRequires:  mvn(org.apache.parquet:parquet-column)
BuildRequires:  mvn(org.apache.parquet:parquet-common)
BuildRequires:  mvn(org.apache.parquet:parquet-encoding)
BuildRequires:  mvn(org.apache.parquet:parquet-hadoop)
BuildRequires:  mvn(org.apache.santuario:xmlsec)
BuildRequires:  mvn(org.apache.tez:tez-api)
BuildRequires:  mvn(org.apache.tez:tez-common)
BuildRequires:  mvn(org.apache.tez:tez-dag)
BuildRequires:  mvn(org.apache.tez:tez-mapreduce)
BuildRequires:  mvn(org.apache.tez:tez-protobuf-history-plugin)
BuildRequires:  mvn(org.apache.tez:tez-runtime-internals)
BuildRequires:  mvn(org.apache.tez:tez-runtime-library)
BuildRequires:  mvn(org.apache.tez:tez-tests::tests:)
BuildRequires:  mvn(org.apache.thrift:libfb303)
# The Hive SerDe protocols override the Thrift UUID methods.
BuildRequires:  mvn(org.apache.thrift:libthrift) >= 0.18.1
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.codehaus.groovy:groovy-all)
BuildRequires:  mvn(org.codehaus.jackson:jackson-core-asl)
BuildRequires:  mvn(org.codehaus.jackson:jackson-mapper-asl)
BuildRequires:  mvn(org.codehaus.janino:commons-compiler)
BuildRequires:  mvn(org.codehaus.janino:janino)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.datanucleus:datanucleus-api-jdo)
BuildRequires:  mvn(org.datanucleus:datanucleus-core)
BuildRequires:  mvn(org.datanucleus:datanucleus-maven-plugin)
BuildRequires:  mvn(org.datanucleus:datanucleus-rdbms)
BuildRequires:  mvn(org.datanucleus:javax.jdo)
BuildRequires:  mvn(org.eclipse.jetty:apache-jsp)
BuildRequires:  mvn(org.eclipse.jetty:jetty-http)
BuildRequires:  mvn(org.eclipse.jetty:jetty-rewrite)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util)
BuildRequires:  mvn(org.eclipse.jetty:jetty-webapp)
BuildRequires:  mvn(org.fusesource.jansi:jansi)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.glassfish.jersey.ext:jersey-wadl-doclet)
BuildRequires:  mvn(org.graalvm.js:js-language)
BuildRequires:  mvn(org.graalvm.js:js-scriptengine)
BuildRequires:  mvn(org.immutables:value)
BuildRequires:  mvn(org.immutables:value-annotations)
BuildRequires:  mvn(org.jamon:jamon-maven-plugin)
BuildRequires:  mvn(org.jamon:jamon-runtime)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.jline:jline-builtins)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-terminal)
BuildRequires:  mvn(org.jline:jline-terminal-jni)
BuildRequires:  mvn(org.jodd:jodd-util)
BuildRequires:  mvn(org.jruby:jruby-core)
BuildRequires:  mvn(org.jooq:joou)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.mariadb.jdbc:mariadb-java-client)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.mozilla:rhino)
BuildRequires:  mvn(org.openjdk.jmh:jmh-core)
BuildRequires:  mvn(org.openjdk.jmh:jmh-generator-annprocess)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.pac4j:pac4j-core)
BuildRequires:  mvn(org.pac4j:pac4j-javaee)
BuildRequires:  mvn(org.pac4j:pac4j-saml) >= 5
BuildRequires:  mvn(org.postgresql:postgresql)
BuildRequires:  mvn(org.python:jython)
BuildRequires:  mvn(org.reflections:reflections)
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap)
BuildRequires:  mvn(org.slf4j:jul-to-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.springframework.ldap:spring-ldap-core)
BuildRequires:  mvn(org.springframework:spring-core)
BuildRequires:  mvn(org.springframework:spring-jdbc)
BuildRequires:  mvn(sqlline:sqlline)

Requires:       gawk
Requires:       hadoop
Requires:       java-headless
Requires:       mvn(io.opentelemetry:opentelemetry-common)
Requires:       mvn(jakarta.el:jakarta.el-api:3)
Requires:       mvn(org.jooq:joou)
Requires:       procps
Requires:       tez
Requires:       which
Provides:       bundled(datasketches-hive) = %{sketches_version}

%patchlist
# Oracle users supply the optional JDBC driver at runtime.
2000-metastore-optional-oracle-jdbc.patch
# Adapt transaction recovery and metric subscriptions to the Kafka 4 client.
2001-delegate-kafka-client-instance-id.patch
# Adapt Pig to the packaged Java APIs and backport its JLine 2 input reader.
2002-pig-system-libraries.patch
# Use Hive's shim selection for Pig UDFs and ORC storage on Hadoop 3.
2003-pig-use-hive-shim-loader.patch
# Use the distribution HBase client and MapReduce APIs.
2004-support-hbase-3.patch
# Preserve Hive decimal precision and scale with Calcite 1.42.
2005-hive-calcite-decimal.patch
# Handle the additional Calcite 1.42 visitor methods in Hive.
2006-hive-calcite-visitors.patch
# Keep the query and task attributes independent of SDK internals.
2007-hive-use-public-opentelemetry-attributes.patch
# Caffeine 3 requires a CacheKey in getIfPresent.
2008-type-metastore-cache-lookups.patch
# Use the pac4j 5 Java EE adapter with the existing javax.servlet stack.
2009-use-pac4j-javaee-session-store.patch
# Backport HIVE-30041 UUID support for the two Hive SerDe protocols.
1000-support-thrift-uuid.patch
# Backport the Calcite planner fix from HIVE-29641.
1001-strip-hep-vertices.patch

%description
Apache Hive provides a SQL interface for data stored in distributed
file systems. It includes HiveServer2, the Metastore, the Beeline
client, and the standalone Hive JDBC driver.

%global hive_version %{version}

%package -n pig
Summary:        Apache Pig dataflow language and Hadoop execution libraries
Version:        %{pig_version}
BuildArch:      noarch
URL:            https://pig.apache.org/
License:        Apache-2.0 AND Apache-1.1
Provides:       bundled(parquet-pig) = %{parquet_pig_version}

%description -n pig
Apache Pig provides a high-level dataflow language for analysing large
data sets. Its library includes Hadoop and Tez execution engines, script
engines and Hive, Parquet, HBase and Accumulo integration.

%prep
%setup -q -n apache-hive-%{hive_version}-src -a 2 -a 3 -a 4
%autopatch -p1

# Skip QA, site generation and online license downloads. The packaging
# modules still assemble the binary license files from the source tree.
%pom_remove_plugin -r :maven-checkstyle-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :spotless-maven-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-jxr-plugin
%pom_remove_plugin -r :maven-surefire-plugin
%pom_remove_plugin :license-maven-plugin packaging standalone-metastore/packaging

# GraalJS 23.1 publishes the language implementation as js-language.
%pom_change_dep org.graalvm.js:js :js-language . ql
graal_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.graalvm.js:js-language)')"
%pom_xpath_set 'pom:properties/pom:graalvm.version' "$graal_version"

# java.xml includes StAX. Use gRPC's system Netty transport.
%pom_remove_dep stax:stax-api ql
%pom_change_dep io.grpc:grpc-netty-shaded io.grpc:grpc-netty standalone-metastore/metastore-common

# The client, query engine and HPL/SQL import JetBrains nullability annotations.
%pom_add_dep org.jetbrains:annotations:any:provided standalone-metastore/metastore-client ql hplsql

# ReplTxnWork never uses the private CGLIB type from Guice's shaded JAR.
sed -i '/^import com\.google\.inject\.internal\.cglib\.core\.\$MethodInfoTransformer;$/d' \
    ql/src/java/org/apache/hadoop/hive/ql/plan/ReplTxnWork.java

# RangerRestClientImpl imports the Jersey 1 client excluded from the Atlas graph.
%pom_add_dep com.sun.jersey:jersey-client ql
# WebHCat uses the Jersey 1 server API and its WADL resource generator.
%pom_add_dep com.sun.jersey:jersey-server:any hcatalog/webhcat/svr

# Merge Log4j plugin metadata in Beeline's shaded JAR with the Apache extension.
%pom_change_dep com.github.edwgiz:maven-shade-plugin.log4j2-cachefile-transformer org.apache.logging.log4j:log4j-transform-maven-shade-plugin-extensions:any beeline
%pom_xpath_set "pom:transformer/@implementation[.='com.github.edwgiz.mavenShadePlugin.log4j2CacheTransformer.PluginsCacheFileTransformer']" \
    org.apache.logging.log4j.maven.plugins.shade.transformer.Log4j2PluginCacheFileTransformer beeline

# The servlet context moved to pac4j-javaee and SAML now uses OpenSAML 4.
%pom_change_dep org.pac4j:pac4j-saml-opensamlv3 :pac4j-saml:any . service
%pom_add_dep org.pac4j:pac4j-javaee:any service standalone-metastore/metastore-server

# apache-orc builds storage-api first from this same Hive source archive.
# Keep all consumers on that RPM so the API has a single Maven provider.
%pom_disable_module storage-api

# Hive registers these functions in hive-exec, which also defines their UDF
# interfaces. Compile them together. The metastore only needs the Java API.
cp -p datasketches-hive-%{sketches_version}/LICENSE LICENSE-datasketches
cp -p datasketches-hive-%{sketches_version}/NOTICE NOTICE-datasketches
cp -a datasketches-hive-%{sketches_version}/src/main/java/org/apache/datasketches ql/src/java/org/apache/
%pom_change_dep org.apache.datasketches:datasketches-hive :datasketches-java:any . ql standalone-metastore standalone-metastore/metastore-server

# Shade the Parquet modules used by the query engine directly.
%pom_xpath_set "pom:dependency/pom:artifactId[.='parquet-hadoop-bundle']" parquet-hadoop . ql serde
%pom_xpath_set "pom:include[.='org.apache.parquet:parquet-hadoop-bundle']" 'org.apache.parquet:parquet-*' ql
%pom_xpath_remove "pom:filter[pom:artifact='org.apache.parquet:parquet-hadoop-bundle']" jdbc

# The metastore has its own ANTLR 4 property. The root antlr.version selects ANTLR 3.
antlr4_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.antlr:antlr4-runtime)')"
%pom_xpath_set 'pom:properties/pom:antlr4.version' "$antlr4_version"
%pom_xpath_set 'pom:properties/pom:antlr.version' "$antlr4_version" standalone-metastore

# Avatica uses the distribution Protobuf runtime. Keep the same version
# in the query engine bundle and the server class path.
protobuf_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(com.google.protobuf:protobuf-java)')"
%pom_xpath_set 'pom:properties/pom:protobuf.version' "$protobuf_version" . standalone-metastore

# Guava's future implementation calls failureaccess in the relocated package.
%pom_xpath_inject "pom:execution[pom:id='build-exec-bundle']/pom:configuration/pom:artifactSet/pom:includes" \
    '<include>com.google.guava:failureaccess</include>' ql

# Use the distribution versions for the release filenames and selected APIs.
hadoop_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.hadoop:hadoop-common)')"
hbase_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.hbase:hbase-client)')"
libthrift_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.thrift:libthrift)')"
libfb303_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.thrift:libfb303)')"
%pom_xpath_set 'pom:properties/pom:hadoop.version' "$hadoop_version" . standalone-metastore
%pom_xpath_set 'pom:properties/pom:hbase.version' "$hbase_version"
# HBASE-24169 merged hbase-hadoop2-compat into hbase-hadoop-compat.
# Both consumers already declare the merged artifact.
%pom_remove_dep org.apache.hbase:hbase-hadoop2-compat . hbase-handler llap-server
%pom_xpath_set 'pom:properties/pom:libthrift.version' "$libthrift_version" . standalone-metastore
%pom_xpath_set 'pom:properties/pom:libfb303.version' "$libfb303_version" . standalone-metastore
kafka_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.kafka:kafka-clients)')"
%pom_xpath_set 'pom:properties/pom:kafka.version' "$kafka_version"

# CachedClientPool needs generated key types outside the Error Prone profile.
%pom_add_plugin :maven-compiler-plugin iceberg/iceberg-catalog '
  <configuration>
    <annotationProcessors>
      <annotationProcessor>org.immutables.processor.ProxyProcessor</annotationProcessor>
    </annotationProcessors>
  </configuration>'

# Error Prone here is a build-time lint pass, independent of the tools.
# Select JMH's processor explicitly so javac generates a runnable benchmark list.
%pom_remove_plugin :maven-compiler-plugin standalone-metastore/metastore-tools/{tools-common,metastore-benchmarks}
%pom_add_plugin :maven-compiler-plugin standalone-metastore/metastore-tools/metastore-benchmarks '
  <configuration>
    <annotationProcessors>
      <annotationProcessor>org.openjdk.jmh.generators.BenchmarkProcessor</annotationProcessor>
    </annotationProcessors>
  </configuration>'

# Leave testutils and the metastore tools in the reactor, including JMH.
# Skip only the test classes and their class paths.
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:artifactId='hive-llap-common' and pom:classifier='tests']" llap-server
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:artifactId='mockito-inline']" iceberg
%pom_xpath_remove -r "pom:dependencies/pom:dependency[pom:scope='test']"

# Use the shared JJWT parser builder and Jackson provider for LLAP.
# Keep the secret provider's signing key and require a signed claims object.
sed -i 's/\.parseClaimsJws(jwt)/.build()\n        .parseSignedClaims(jwt)/' \
    llap-common/src/java/org/apache/hadoop/hive/llap/security/LlapExtClientJwtHelper.java
sed -i 's/io\.jsonwebtoken\.io\.JacksonSerializer/io.jsonwebtoken.jackson.io.JacksonSerializer/' \
    llap-server/src/java/org/apache/hadoop/hive/llap/cli/service/AsyncTaskCopyLocalJars.java

# Use modular JLine artifacts and select a native terminal for the CLI.
%pom_change_dep org.jline:jline org.jline:jline-reader . beeline cli common
%pom_change_dep org.jline:jline org.jline:jline-terminal standalone-metastore standalone-metastore/metastore-server
%pom_add_dep org.jline:jline-terminal:any beeline cli llap-server
%pom_add_dep org.jline:jline-builtins:any beeline
%pom_add_dep org.jline:jline-terminal-jni:any:runtime beeline cli

# The binary directory contains the Beeline scripts and libraries. Skip the
# separate Beeline and source archives and use the assembled directory directly.
%pom_xpath_remove "pom:execution[pom:id='assemble-beeline']" packaging
%pom_xpath_remove "pom:descriptor[contains(.,'/src.xml')]" packaging standalone-metastore/packaging
%pom_xpath_remove "//*[local-name()='format' and .!='dir']" packaging/src/main/assembly/bin.xml standalone-metastore/packaging/src/assembly/bin.xml

# Use the installed compiler with the Protobuf generator on both architectures.
%pom_xpath_remove -rf pom:protocArtifact
%pom_xpath_replace 'pom:outputTarget[pom:type="grpc-java"]/pom:pluginArtifact' '<pluginPath>%{_bindir}/protoc-gen-grpc-java</pluginPath>' standalone-metastore/metastore-common
# Spark uses the unshaded query engine. The JDBC client also has a standalone JAR.
# Pig's Hive UDFs and ORC storage depend on the query engine. HCatalog in
# turn needs Pig. One reactor builds QL, Pig and HCatalog in that order.
pig=pig-release-%{pig_version}
parquet=parquet-java-apache-parquet-%{parquet_pig_version}
cp -p "$parquet/LICENSE" "$pig/LICENSE-parquet"
cp -p "$parquet/NOTICE" "$pig/NOTICE-parquet"
cp -a "$parquet/parquet-pig/src/main/java/org/apache/parquet" "$pig/src/org/apache/"
pushd "$pig"
# Use the HBase 3 scanner, row filter and client interfaces in Pig.
sed -i -e 's/hbase.filter.CompareFilter.CompareOp;/hbase.CompareOperator;/' \
    -e 's/\<CompareOp\>/CompareOperator/g' \
    -e 's/scan.setStartRow(/scan.withStartRow(/g' \
    -e 's/scan.setStopRow(/scan.withStopRow(/g' \
    -e 's/scan.setTimeStamp(/scan.setTimestamp(/g' \
    -e 's/hbase.client.HTable.class/hbase.client.Table.class/' \
    -e 's/filterRowKey(key, 0, key.length)/filterRowKey(org.apache.hadoop.hbase.PrivateCellUtil.createFirstOnRow(key))/' \
    src/org/apache/pig/backend/hadoop/hbase/{HBaseStorage,HBaseTableInputFormat}.java
# Preserve the original Apache 1.1 notices on the four split-aware bzip2 sources.
sed -n '/^ \* The Apache Software License, Version 1.1/,/^ \*\//p' \
    lib-src/bzip2/org/apache/tools/bzip2r/*.java > LICENSE-bzip2r
# Hadoop 3 reports these statistics through the standard FileSystem API.
sed -i 's/dfs.getRawCapacity()/dfs.getStatus().getCapacity()/;s/dfs.getRawUsed()/dfs.getStatus().getUsed()/' \
    src/org/apache/pig/backend/hadoop/datastorage/HDataStorage.java
# Hive now provides the old object inspector compatibility classes.
rm -rf src/org/apache/hadoop/hive
cp -a shims/src/hadoop23/org lib-src/bzip2/org src/
sed -e 's/@PIG_VERSION@/%{pig_version}/g' -e 's/@HIVE_VERSION@/%{hive_version}/g' \
    %{SOURCE5} > pom.xml
generated=$PWD/src/org/apache/pig
parser=$generated/parser
antlr=$(xmvn-resolve org.antlr:antlr-complete)
javacc=$(xmvn-resolve net.java.dev.javacc:javacc)
(
    cd "$parser"
    java -cp "$antlr" org.antlr.Tool -fo "$parser" QueryLexer.g
    java -cp "$antlr" org.antlr.Tool -fo "$parser" -lib "$parser" QueryParser.g
    java -cp "$antlr" org.antlr.Tool -fo "$parser" -lib "$parser" \
        AstPrinter.g AliasMasker.g AstValidator.g LogicalPlanGenerator.g
)
for file in tools/pigscript/parser/PigScriptParser tools/parameters/{PigFileParser,ParamLoader}; do
    java -cp "$javacc" javacc -OUTPUT_DIRECTORY="$(dirname "$generated/$file")" "$generated/$file.jj"
done
popd
%pom_xpath_inject pom:project/pom:modules "<module>$pig</module>"
# The h2 coordinate refers to this same Hadoop implementation.
%pom_xpath_remove "pom:dependency[pom:artifactId='pig']/pom:classifier" hcatalog/hcatalog-pig-adapter
%mvn_alias org.apache.pig:pig :::h2:
%mvn_file org.apache.pig:pig pig/pig
%mvn_package org.apache.pig:pig pig

%mvn_package org.apache.hive:hive-exec::core: __default
%mvn_package org.apache.hive:hive-jdbc::standalone: __default

%build -p
export JAVA_HOME=%{java_home}
export PROTOC_PATH=%{_libexecdir}/protobuf-25/protoc

%install -a
hive_root=%{buildroot}%{hive_home}
install -d "$hive_root" %{buildroot}%{_sysconfdir} %{buildroot}%{_bindir}
cp -a packaging/target/apache-hive-%{hive_version}-bin/apache-hive-%{hive_version}-bin/. "$hive_root/"
mv "$hive_root/conf" %{buildroot}%{_sysconfdir}/hive
ln -rs %{buildroot}%{_sysconfdir}/hive "$hive_root/conf"

# Hive loads service definitions into the calling shell.
chmod 0644 "$hive_root/bin/hive-config.sh" "$hive_root/scripts/llap/bin/llap-daemon-env.sh"
find "$hive_root/bin/ext" -type f -name '*.sh' \
    -exec sed -i '1{/^#!/d;}' {} + -exec chmod 0644 {} +
sed -i '1{/^#!/d;}' %{buildroot}%{_sysconfdir}/hive/hive-env.sh.template
sed -i '1i#!/bin/bash' "$hive_root/bin/replstats.sh"
hcat="$hive_root/hcatalog"
for config in "$hcat"/{bin/common.sh,libexec/hcat-config.sh,sbin/webhcat_config.sh}; do
    sed -i '1{/^#!/d;}' "$config"
    chmod 0644 "$config"
done
find "$hive_root/bin" "$hcat/bin" "$hcat/sbin" "$hive_root/scripts/llap/bin" \
    -type f -perm /111 -exec sed -i '1s|^#!/usr/bin/env bash[[:space:]]*$|#!/bin/bash|' {} +

# Use the installed product directories for HCatalog's RPM defaults.
sed -i '/^find_hadoop_home$/i export HIVE_HOME="${HIVE_HOME:-%{hive_home}}"' "$hcat/libexec/hcat-config.sh"
sed -i 's|HADOOP_PREFIX:-$HADOOP_DIR|HADOOP_PREFIX:-%{_libexecdir}/hadoop|' "$hcat/bin/common.sh"
sed -i 's|/usr/lib/hive|%{hive_home}|g' "$hcat/bin/hcat"
sed -i 's|/usr/lib/hbase|%{_libexecdir}/hbase|g' "$hive_root/bin/hive"
sed -i -e '/^def findHadoop():$/a\    os.environ.setdefault("HADOOP_HOME", os.environ.get("HADOOP_PREFIX", "%{_libexecdir}/hadoop"))' \
    -e 's|buildAbsPath(\["usr", "lib", "hive"\])|"%{hive_home}"|' "$hcat"/{bin,sbin}/hcatcfg.py
chmod 0644 "$hcat"/{bin,sbin}/hcatcfg.py
sed -i '/^  import hcatcfg$/a\  hcatcfg.findHive()' "$hcat/sbin/hcat_server.py"
sed -i '1c#!%{_bindir}/python3' "$hcat"/{bin/hcat.py,sbin/hcat_server.py} "$hive_root/scripts/llap/yarn/package.py"
chmod 0755 "$hive_root/scripts/llap/yarn/package.py"
sed -i 's|^  python |  python3 |' "$hive_root/bin/ext/llap.sh"

# Keep the HCatalog server GC log with unified logging on the system JDK.
sed -i -e 's| -XX:+UseConcMarkSweepGC||' -e 's|-Xloggc:|-Xlog:gc*:file=|' \
    -e 's| -verbose:gc -XX:+PrintGCDetails -XX:+PrintGCTimeStamps -XX:+PrintGCDateStamps|:time,uptime|' \
    "$hcat"/sbin/hcat_server.{sh,py}

# Keep the Python 2 Thrift clients as reference sources on Python 3 systems.
pyroot="$hive_root/lib/py"
sed -i '1{/^#!/d;}' "$pyroot"/fb303/{FacebookBase.py,FacebookService-remote} \
    "$pyroot/fb303_scripts/fb303_simple_mgmt.py"
find "$pyroot" -type f \( -name '*.py' -o -name '*.c' -o -name FacebookService-remote \) \
    -exec chmod 0644 {} +

# These are sources for optional Thrift accelerators. The clients load
# compiled PHP or Python extensions when available.
install -d thrift-sources/php thrift-sources/python
mv "$hive_root/lib/php/ext/thrift_protocol" thrift-sources/php/
rmdir "$hive_root/lib/php/ext"
mv "$pyroot/thrift/protocol/fastbinary.c" thrift-sources/python/

find "$hive_root/lib" -name '*.pom' -delete
%mvn_subst "$hive_root/lib" "$hive_root/hcatalog" "$hive_root/examples"

# The assembly uses older POMs. Calcite needs jOOU for unsigned values
# and OpenTelemetry loads ComponentLoader from its common artifact.
for coord in org.jooq:joou io.opentelemetry:opentelemetry-common; do
    if ! compgen -G "$hive_root/lib/${coord#*:}*.jar" >/dev/null; then
        ln -s "$(find-jar "$coord")" "$hive_root/lib/"
    fi
done

# The upstream distribution expects a separate Tez installation.
# HiveServer2 loads the Tez DAG classes before it accepts connections.
for lib in hadoop-shim hadoop-shim-2.8 tez-common tez-dag tez-mapreduce \
           tez-runtime-internals tez-runtime-library; do
    ln -s %{_javadir}/tez/$lib.jar "$hive_root/lib/"
done

# Embedded POMs can identify a dependency of a shaded JAR. Explicitly link
# the handler, standalone driver and the API that still uses javax.el.
ln -rsfn %{buildroot}%{_javadir}/hive/hive-iceberg-handler.jar "$hive_root/lib/hive-iceberg-handler-%{hive_version}.jar"
ln -sfn %{_javadir}/jakarta-el/jakarta.el-api-3.jar "$hive_root/lib/jakarta.el-api-3.jar"
ln -rsfn %{buildroot}%{_javadir}/hive/hive-jdbc-standalone.jar "$hive_root/jdbc/hive-jdbc-%{hive_version}-standalone.jar"
ln -rsfn %{buildroot}%{_javadir}/hive/hive-contrib.jar "$hive_root/contrib/hive-contrib-%{hive_version}.jar"
find "$hive_root" -type l -name '*.jar' | while read -r jar; do
    target=$(readlink "$jar")
    case "$target" in
        %{_prefix}/*) ln -srf "%{buildroot}$target" "$jar" ;;
    esac
done

install -pm 0755 %{SOURCE1} %{buildroot}%{_bindir}/hive
# PySpark also provides /usr/bin/beeline.
ln -s hive %{buildroot}%{_bindir}/hive-beeline
for command in hiveserver2 schematool hplsql metatool; do
    ln -s hive "%{buildroot}%{_bindir}/$command"
done

%files -f .mfiles
%doc README.md RELEASE_NOTES.txt thrift-sources
%license LICENSE NOTICE
%license LICENSE-datasketches NOTICE-datasketches
%dir %{_sysconfdir}/hive
%config(noreplace) %{_sysconfdir}/hive/*
%{_bindir}/hive-beeline
%{_bindir}/hive
%{_bindir}/hiveserver2
%{_bindir}/hplsql
%{_bindir}/metatool
%{_bindir}/schematool
%{hive_home}/

%files -n pig -f .mfiles-pig
%doc pig-release-%{pig_version}/README.txt
%license pig-release-%{pig_version}/LICENSE.txt pig-release-%{pig_version}/NOTICE.txt
%license pig-release-%{pig_version}/LICENSE-parquet pig-release-%{pig_version}/NOTICE-parquet
%license pig-release-%{pig_version}/LICENSE-bzip2r

%changelog
%autochangelog
