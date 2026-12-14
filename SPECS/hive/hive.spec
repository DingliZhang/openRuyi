# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hive_home %{_libexecdir}/hive
%global hadoop_version 3.5.0
%global hbase_version 2.6.7
%global java_home %{_libdir}/jvm/java-25-openjdk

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
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Pdist -Dhadoop.version=%{hadoop_version} -Dhbase.version=%{hbase_version}

BuildRequires:  grpc-java-compiler
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  protobuf25-compiler
BuildRequires:  mvn(com.amazonaws.secretsmanager:aws-secretsmanager-caching-java)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-bundle)
BuildRequires:  mvn(com.carrotsearch:hppc)
BuildRequires:  mvn(com.cronutils:cron-utils)
BuildRequires:  mvn(com.diffplug.spotless:spotless-maven-plugin)
BuildRequires:  mvn(com.esotericsoftware.kryo:kryo5)
BuildRequires:  mvn(com.esotericsoftware:kryo-shaded)
BuildRequires:  mvn(com.esri.geometry:esri-geometry-api)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-smile)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:2.16.1)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.github.edwgiz:maven-shade-plugin.log4j2-cachefile-transformer)
BuildRequires:  mvn(com.github.joshelser:dropwizard-metrics-hadoop-metrics2-reporter)
BuildRequires:  mvn(com.github.os72:protoc-jar-maven-plugin)
BuildRequires:  mvn(com.github.tomakehurst:wiremock-jre8-standalone)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.code.tempus-fugit:tempus-fugit)
BuildRequires:  mvn(com.google.flatbuffers:flatbuffers-java)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.guava:guava-testlib)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(com.h2database:h2)
BuildRequires:  mvn(com.jayway.jsonpath:json-path)
BuildRequires:  mvn(com.lmax:disruptor)
BuildRequires:  mvn(com.microsoft.sqlserver:mssql-jdbc)
BuildRequires:  mvn(com.mysql:mysql-connector-j)
BuildRequires:  mvn(com.nimbusds:nimbus-jose-jwt)
BuildRequires:  mvn(com.nimbusds:oauth2-oidc-sdk)
BuildRequires:  mvn(com.opencsv:opencsv)
BuildRequires:  mvn(com.oracle.database.jdbc:ojdbc8)
BuildRequires:  mvn(com.sun.jersey.contribs:jersey-multipart)
BuildRequires:  mvn(com.sun.jersey:jersey-core)
BuildRequires:  mvn(com.sun.jersey:jersey-json)
BuildRequires:  mvn(com.sun.jersey:jersey-servlet)
BuildRequires:  mvn(com.tdunning:json)
BuildRequires:  mvn(com.zaxxer:HikariCP)
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-configuration:commons-configuration)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(de.skuzzle.enforcer:restrict-imports-enforcer-rule)
BuildRequires:  mvn(info.picocli:picocli)
BuildRequires:  mvn(io.confluent:kafka-avro-serializer)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core:3.1.0)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-json:3.1.0)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-jvm:3.1.0)
BuildRequires:  mvn(io.grpc:grpc-netty-shaded)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-api)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-impl)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-jackson)
BuildRequires:  mvn(io.netty:netty)
BuildRequires:  mvn(io.netty:netty-all)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-logging)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-otlp)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-extension-autoconfigure)
BuildRequires:  mvn(jakarta.jms:jakarta.jms-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(javax.validation:validation-api)
BuildRequires:  mvn(javax.ws.rs:javax.ws.rs-api)
BuildRequires:  mvn(javolution:javolution)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.sf.jpam:jpam)
BuildRequires:  mvn(net.sf.supercsv:super-csv)
BuildRequires:  mvn(org.antlr:ST4)
BuildRequires:  mvn(org.antlr:antlr-runtime)
BuildRequires:  mvn(org.antlr:antlr3-maven-plugin)
BuildRequires:  mvn(org.antlr:antlr4-maven-plugin)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.antlr:stringtemplate)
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
BuildRequires:  mvn(org.apache.calcite:calcite-core)
BuildRequires:  mvn(org.apache.calcite:calcite-druid)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-dbcp2)
BuildRequires:  mvn(org.apache.commons:commons-exec)
BuildRequires:  mvn(org.apache.commons:commons-jexl3)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.curator:apache-curator:pom:5.7.1)
BuildRequires:  mvn(org.apache.curator:curator-client)
BuildRequires:  mvn(org.apache.curator:curator-framework)
BuildRequires:  mvn(org.apache.curator:curator-recipes)
BuildRequires:  mvn(org.apache.curator:curator-test)
BuildRequires:  mvn(org.apache.datasketches:datasketches-hive)
BuildRequires:  mvn(org.apache.derby:derby)
BuildRequires:  mvn(org.apache.directory.server:apacheds-server-integ)
BuildRequires:  mvn(org.apache.directory.server:apacheds-test-framework)
BuildRequires:  mvn(org.apache.druid.extensions:druid-bloom-filter)
BuildRequires:  mvn(org.apache.druid.extensions:druid-hdfs-storage)
BuildRequires:  mvn(org.apache.druid.extensions:mysql-metadata-storage)
BuildRequires:  mvn(org.apache.druid.extensions:postgresql-metadata-storage)
BuildRequires:  mvn(org.apache.druid:druid-indexing-hadoop)
BuildRequires:  mvn(org.apache.druid:druid-processing)
BuildRequires:  mvn(org.apache.druid:druid-server)
BuildRequires:  mvn(org.apache.hadoop:hadoop-annotations)
BuildRequires:  mvn(org.apache.hadoop:hadoop-archives)
BuildRequires:  mvn(org.apache.hadoop:hadoop-auth)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-distcp)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-hs)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-jobclient)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-jobclient::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-minicluster)
BuildRequires:  mvn(org.apache.hadoop:hadoop-minikdc)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-registry)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-server-resourcemanager)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-server-tests::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-services-core)
BuildRequires:  mvn(org.apache.hbase:hbase-client)
BuildRequires:  mvn(org.apache.hbase:hbase-common)
BuildRequires:  mvn(org.apache.hbase:hbase-common::tests:)
BuildRequires:  mvn(org.apache.hbase:hbase-hadoop-compat)
BuildRequires:  mvn(org.apache.hbase:hbase-hadoop-compat::tests:)
BuildRequires:  mvn(org.apache.hbase:hbase-hadoop2-compat)
BuildRequires:  mvn(org.apache.hbase:hbase-hadoop2-compat::tests:)
BuildRequires:  mvn(org.apache.hbase:hbase-mapreduce)
BuildRequires:  mvn(org.apache.hbase:hbase-mapreduce::tests:)
BuildRequires:  mvn(org.apache.hbase:hbase-server)
BuildRequires:  mvn(org.apache.hbase:hbase-server::tests:)
BuildRequires:  mvn(org.apache.hbase:hbase-testing-util::tests:)
BuildRequires:  mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5-h2)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.iceberg:iceberg-api)
BuildRequires:  mvn(org.apache.iceberg:iceberg-api::tests:)
BuildRequires:  mvn(org.apache.iceberg:iceberg-bundled-guava)
BuildRequires:  mvn(org.apache.iceberg:iceberg-common)
BuildRequires:  mvn(org.apache.iceberg:iceberg-core)
BuildRequires:  mvn(org.apache.iceberg:iceberg-core::tests:)
BuildRequires:  mvn(org.apache.iceberg:iceberg-data)
BuildRequires:  mvn(org.apache.iceberg:iceberg-open-api::test-fixtures:)
BuildRequires:  mvn(org.apache.iceberg:iceberg-orc)
BuildRequires:  mvn(org.apache.iceberg:iceberg-parquet)
BuildRequires:  mvn(org.apache.ivy:ivy)
BuildRequires:  mvn(org.apache.kafka:kafka-clients)
BuildRequires:  mvn(org.apache.kafka:kafka-clients::test:)
BuildRequires:  mvn(org.apache.kafka:kafka_2.12)
BuildRequires:  mvn(org.apache.kafka:kafka_2.12::test:)
BuildRequires:  mvn(org.apache.kudu:kudu-client)
BuildRequires:  mvn(org.apache.kudu:kudu-test-utils)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core-test)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j-impl)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-web)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-checkstyle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jxr-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-surefire-plugin)
BuildRequires:  mvn(org.apache.orc:orc-core)
BuildRequires:  mvn(org.apache.orc:orc-tools)
BuildRequires:  mvn(org.apache.parquet:parquet-column::tests:)
BuildRequires:  mvn(org.apache.parquet:parquet-hadoop-bundle)
BuildRequires:  mvn(org.apache.pig:pig)
BuildRequires:  mvn(org.apache.pig:pig::h2:)
BuildRequires:  mvn(org.apache.rat:apache-rat-plugin)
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
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.awaitility:awaitility)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.codehaus.groovy:groovy-all)
BuildRequires:  mvn(org.codehaus.janino:commons-compiler)
BuildRequires:  mvn(org.codehaus.janino:janino)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:license-maven-plugin)
BuildRequires:  mvn(org.cyclonedx:cyclonedx-maven-plugin)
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
BuildRequires:  mvn(org.graalvm.js:js)
BuildRequires:  mvn(org.graalvm.js:js-scriptengine)
BuildRequires:  mvn(org.hamcrest:hamcrest-all)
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
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires:  mvn(org.keycloak:keycloak-admin-client)
BuildRequires:  mvn(org.mariadb.jdbc:mariadb-java-client)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.mockito:mockito-inline)
BuildRequires:  mvn(org.openjdk.jmh:jmh-core)
BuildRequires:  mvn(org.openjdk.jmh:jmh-generator-annprocess)
BuildRequires:  mvn(org.pac4j:pac4j-core)
BuildRequires:  mvn(org.pac4j:pac4j-saml-opensamlv3)
BuildRequires:  mvn(org.postgresql:postgresql)
BuildRequires:  mvn(org.reflections:reflections)
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap)
BuildRequires:  mvn(org.skyscreamer:jsonassert)
BuildRequires:  mvn(org.slf4j:jul-to-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.springframework.ldap:spring-ldap-core)
BuildRequires:  mvn(org.springframework:spring-core)
BuildRequires:  mvn(org.springframework:spring-jdbc)
BuildRequires:  mvn(org.testcontainers:mariadb)
BuildRequires:  mvn(org.testcontainers:mssqlserver)
BuildRequires:  mvn(org.testcontainers:mysql)
BuildRequires:  mvn(org.testcontainers:oracle-xe)
BuildRequires:  mvn(org.testcontainers:postgresql)
BuildRequires:  mvn(org.testcontainers:testcontainers)
BuildRequires:  mvn(sqlline:sqlline)
BuildRequires:  mvn(stax:stax-api)
BuildRequires:  mvn(uk.org.webcompere:system-stubs-core)

Requires:       hadoop
Requires:       java-25-openjdk-headless
Requires:       tez

%description
Apache Hive provides a SQL interface for data stored in distributed
file systems. It includes HiveServer2, the Metastore, the Beeline
client, and the standalone Hive JDBC driver.

%prep
%autosetup -n apache-hive-%{version}-src
# The metastore has its own ANTLR 4 property. The root antlr.version selects ANTLR 3.
antlr4_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.antlr:antlr4-runtime)')"
%pom_xpath_set 'pom:properties/pom:antlr4.version' "$antlr4_version"
%pom_xpath_set 'pom:properties/pom:antlr.version' "$antlr4_version" standalone-metastore

# Use modular JLine artifacts and select a native terminal for the CLI.
%pom_change_dep org.jline:jline org.jline:jline-reader . beeline cli common hcatalog/hcatalog-pig-adapter
%pom_change_dep org.jline:jline org.jline:jline-terminal standalone-metastore standalone-metastore/metastore-server
%pom_add_dep org.jline:jline-terminal:any beeline cli llap-server
%pom_add_dep org.jline:jline-builtins:any beeline
%pom_add_dep org.jline:jline-terminal-jni:any:runtime beeline cli

# Use the installed compiler with the Protobuf generator on both architectures.
%pom_xpath_remove -rf pom:protocArtifact
%pom_xpath_replace 'pom:outputTarget[pom:type="grpc-java"]/pom:pluginArtifact' '<pluginPath>%{_bindir}/protoc-gen-grpc-java</pluginPath>' standalone-metastore/metastore-common
%mvn_package org.apache.hive:hive-jdbc::standalone:%{version} __default

%build -p
export JAVA_HOME=%{java_home}
export PROTOC_PATH=%{_libexecdir}/protobuf25/protoc

%install -a
install -d %{buildroot}%{hive_home} %{buildroot}%{_sysconfdir} %{buildroot}%{_bindir}
tar -xzf packaging/target/apache-hive-%{version}-bin.tar.gz \
    -C %{buildroot}%{hive_home} --strip-components=1
mv %{buildroot}%{hive_home}/conf %{buildroot}%{_sysconfdir}/hive
ln -s %{_sysconfdir}/hive %{buildroot}%{hive_home}/conf

install -pm 0755 %{SOURCE1} %{buildroot}%{_bindir}/hive
for command in beeline hiveserver2 schematool hplsql metatool; do
    ln -s hive "%{buildroot}%{_bindir}/$command"
done

%files -f .mfiles
%doc README.md RELEASE_NOTES.txt
%license LICENSE NOTICE
%dir %{_sysconfdir}/hive
%config(noreplace) %{_sysconfdir}/hive/*
%{_bindir}/beeline
%{_bindir}/hive
%{_bindir}/hiveserver2
%{_bindir}/hplsql
%{_bindir}/metatool
%{_bindir}/schematool
%{hive_home}/

%changelog
%autochangelog
