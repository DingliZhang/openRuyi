# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hadoop_home     %{_libexecdir}/hadoop
%global protobuf_home   %{_libdir}/protobuf-25
%global avro_version    1.11.5
%global flavor          @BUILD_FLAVOR@%{nil}

Name:           hadoop
Version:        3.5.0
Release:        %autorelease
Summary:        Distributed storage and data processing framework
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND MIT
URL:            https://hadoop.apache.org/
VCS:            git:https://github.com/apache/hadoop.git
#!RemoteAsset:  sha256:45328a7e5a8fb29ca8503f33e5f0269f8fbbce8824ec9127426aad6d1d9af023
Source0:        https://downloads.apache.org/hadoop/common/hadoop-%{version}/hadoop-%{version}-src.tar.gz
Source1:        hadoop-launcher
# Runtime assets pinned by the YARN application catalog yarn.lock.
#!RemoteAsset:  sha256:102a242ea47886696f0b5385e9bc268b23c2b807dd055edd63b26ec115c6ff2f
Source2:        https://registry.npmjs.org/angular/-/angular-1.6.10.tgz
#!RemoteAsset:  sha256:8792412ce19f6921cac22c85faef77b36b9427d6b254b769826e18101e9bcddd
Source3:        https://registry.npmjs.org/angular-route/-/angular-route-1.6.10.tgz
#!RemoteAsset:  sha256:a9de9f9d74b46743821bda60e5f81233c7a2dc83ad4db60d0c0e396dc255fc2a
Source4:        https://registry.npmjs.org/bootstrap/-/bootstrap-3.3.7.tgz
#!RemoteAsset:  sha256:2c7c70a1e796c1568ff05d45a8cb2da2a0fc6e37426c65e4eef6ee55e217933e
Source5:        https://registry.npmjs.org/jquery/-/jquery-3.3.1.tgz
#!RemoteAsset:  sha256:250263667e0fc909ebfc50cd0422f8b8b32a8bf70d43515c67a7eac2cb8c4dcf
Source6:        https://registry.npmjs.org/roboto-fontface/-/roboto-fontface-0.10.0.tgz
Source7:        test-fixtures.py
%if "%{flavor}" == "timeline-hbase"
BuildArch:      noarch
%endif
BuildSystem:    maven

%if "%{flavor}" == "timeline-hbase"
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -pl
BuildOption(build):  :hadoop-yarn-server-timelineservice-hbase,:hadoop-yarn-server-timelineservice-hbase-common,:hadoop-yarn-server-timelineservice-hbase-client,:hadoop-yarn-server-timelineservice-hbase-server,:hadoop-yarn-server-timelineservice-hbase-server-2,:hadoop-yarn-server-timelineservice-hbase-tests

BuildRequires:  hadoop = %{version}
BuildRequires:  java-devel
BuildRequires:  javapackages-tools
BuildRequires:  libxml2
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(javax.ws.rs:jsr311-api)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-guava)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs::tests:)
BuildRequires:  mvn(org.apache.hbase:hbase-client)
BuildRequires:  mvn(org.apache.hbase:hbase-common)
BuildRequires:  mvn(org.apache.hbase:hbase-common::tests:)
BuildRequires:  mvn(org.apache.hbase:hbase-server)
BuildRequires:  mvn(org.apache.hbase:hbase-server::tests:)
BuildRequires:  mvn(org.apache.hbase:hbase-shaded-client-byo-hadoop)
BuildRequires:  mvn(org.apache.hbase:hbase-testing-util)
BuildRequires:  mvn(org.apache.hbase:hbase-zookeeper::tests:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet)
BuildRequires:  mvn(org.eclipse.jetty:jetty-webapp)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-server)
BuildRequires:  mvn(org.glassfish.jersey.media:jersey-media-json-jettison)
BuildRequires:  mvn(org.jruby.jcodings:jcodings)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.mockito:mockito-core) >= 5
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)
%else
# This profile uses the local source directory for the legacy RPC schema
# on every architecture, keeping native code on the target CPU.
# Compile and package the upstream test fixtures used by downstream projects.
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Pdist,native,non-x86_64,!x86_64
BuildOption(build):  -Dtar
BuildOption(build):  -Dhadoop.bootstrap
BuildOption(build):  -Dhadoop-aliyun-package
BuildOption(build):  -Dhadoop-aws-package
BuildOption(build):  -Dhadoop-azure-datalake-package
BuildOption(build):  -Dhadoop-cos-package
BuildOption(build):  -Dhadoop-gcp-package
BuildOption(build):  -Dhadoop-huaweicloud-package
BuildOption(build):  -Dhadoop-tos-package
BuildOption(build):  -DskipTests
BuildOption(build):  -Dprotobuf.compiler.version=PATH
BuildOption(build):  -Drequire.openssl
BuildOption(build):  -Drequire.snappy
BuildOption(build):  -Drequire.zstd
BuildOption(build):  -Dos.detected.classifier=linux-%{_target_cpu}

BuildRequires:  binutils
BuildRequires:  boost-devel
BuildRequires:  cmake
BuildRequires:  cyrus-sasl-devel
BuildRequires:  gcc-c++
BuildRequires:  grpc-java-compiler
BuildRequires:  java-devel
BuildRequires:  libxml2
BuildRequires:  maven-local
BuildRequires:  make
BuildRequires:  protobuf-2-compiler
BuildRequires:  protobuf-25-devel
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(libtirpc)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(snappy)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  python3-lxml
BuildRequires:  mvn(at.yawk.lz4:lz4-java)
BuildRequires:  mvn(cglib:cglib)
BuildRequires:  mvn(ch.qos.logback:logback-classic)
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.aliyun.oss:aliyun-sdk-oss)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-base)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-jaxb-annotations)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(com.google.cloud:google-cloud-storage)
BuildRequires:  mvn(com.google.code.findbugs:findbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.inject.extensions:guice-servlet)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(com.googlecode.json-simple:json-simple)
BuildRequires:  mvn(com.huaweicloud:esdk-obs-java)
BuildRequires:  mvn(com.jcraft:jsch)
BuildRequires:  mvn(com.microsoft.azure:azure-cosmosdb)
BuildRequires:  mvn(com.microsoft.azure:azure-data-lake-store-sdk)
BuildRequires:  mvn(com.microsoft.azure:azure-storage)
BuildRequires:  mvn(com.microsoft.sqlserver:mssql-jdbc)
BuildRequires:  mvn(com.nimbusds:nimbus-jose-jwt)
BuildRequires:  mvn(com.qcloud:cos_api-bundle)
BuildRequires:  mvn(com.volcengine:ve-tos-java-sdk-hadoop)
BuildRequires:  mvn(com.zaxxer:HikariCP)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-daemon:commons-daemon)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(commons-net:commons-net)
BuildRequires:  mvn(de.ruedigermoeller:fst)
BuildRequires:  mvn(dnsjava:dnsjava)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core:3.2.4)
BuildRequires:  mvn(io.github.zhtttylz:jdiff)
BuildRequires:  mvn(io.grpc:grpc-core)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.netty:netty-all)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport-native-epoll)
BuildRequires:  mvn(io.netty:netty-transport-native-epoll::linux-%{_target_cpu}:)
BuildRequires:  mvn(io.reactivex:rxjava)
BuildRequires:  mvn(io.swagger:swagger-annotations)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.json:jakarta.json-api)
BuildRequires:  mvn(jakarta.servlet.jsp:jakarta.servlet.jsp-api)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.cache:cache-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(javax.ws.rs:jsr311-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(net.jodah:failsafe)
BuildRequires:  mvn(net.sf.kosmosfs:kfs)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.avro:avro-maven-plugin:%{avro_version})
BuildRequires:  mvn(org.apache.avro:avro:%{avro_version})
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-configuration2)
BuildRequires:  mvn(org.apache.commons:commons-csv)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.curator:curator-client)
BuildRequires:  mvn(org.apache.curator:curator-framework)
BuildRequires:  mvn(org.apache.curator:curator-recipes)
BuildRequires:  mvn(org.apache.curator:curator-test)
BuildRequires:  mvn(org.apache.derby:derby)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-guava)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-protobuf_3_25)
BuildRequires:  mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.kafka:kafka-clients)
BuildRequires:  mvn(org.apache.kerby:kerb-core)
BuildRequires:  mvn(org.apache.kerby:kerb-simplekdc)
BuildRequires:  mvn(org.apache.kerby:kerb-util)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-war-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.solr:solr-solrj)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper::tests:)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.eclipse.jetty.http2:http2-client)
BuildRequires:  mvn(org.eclipse.jetty.http2:http2-common)
BuildRequires:  mvn(org.eclipse.jetty.http2:http2-hpack)
BuildRequires:  mvn(org.eclipse.jetty.http2:http2-http-client-transport)
BuildRequires:  mvn(org.eclipse.jetty.websocket:javax-websocket-server-impl)
BuildRequires:  mvn(org.eclipse.jetty.websocket:websocket-client)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util-ajax)
BuildRequires:  mvn(org.eclipse.jetty:jetty-webapp)
BuildRequires:  mvn(org.eclipse.persistence:org.eclipse.persistence.core)
BuildRequires:  mvn(org.eclipse.persistence:org.eclipse.persistence.moxy)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.ehcache:ehcache)
BuildRequires:  mvn(org.fusesource.leveldbjni:leveldbjni-all)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet)
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet-core)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-client)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-common)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-server)
BuildRequires:  mvn(org.glassfish.jersey.inject:jersey-hk2)
BuildRequires:  mvn(org.glassfish.jersey.media:jersey-media-jaxb)
BuildRequires:  mvn(org.glassfish.jersey.media:jersey-media-json-jettison)
BuildRequires:  mvn(org.glassfish.jersey.test-framework.providers:jersey-test-framework-provider-jetty)
BuildRequires:  mvn(org.glassfish.jersey.test-framework:jersey-test-framework-core)
BuildRequires:  mvn(org.glassfish:javax.json)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.hdrhistogram:HdrHistogram)
BuildRequires:  mvn(org.hsqldb:hsqldb)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-terminal)
BuildRequires:  mvn(org.jruby.jcodings:jcodings)
BuildRequires:  mvn(org.jsonschema2pojo:jsonschema2pojo-core)
BuildRequires:  mvn(org.jsonschema2pojo:jsonschema2pojo-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.mockito:mockito-core) >= 5
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.ojalgo:ojalgo)
BuildRequires:  mvn(org.openjdk.jmh:jmh-core)
BuildRequires:  mvn(org.openjdk.jmh:jmh-generator-annprocess)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.skyscreamer:jsonassert)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j)
BuildRequires:  mvn(org.slf4j:jul-to-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-reload4j)
BuildRequires:  mvn(org.wildfly.openssl:wildfly-openssl-java)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)
BuildRequires:  mvn(org.yaml:snakeyaml)
BuildRequires:  mvn(software.amazon.awssdk:apache-client)
BuildRequires:  mvn(software.amazon.awssdk:arns)
BuildRequires:  mvn(software.amazon.awssdk:auth)
BuildRequires:  mvn(software.amazon.awssdk:aws-core)
BuildRequires:  mvn(software.amazon.awssdk:http-auth-aws)
BuildRequires:  mvn(software.amazon.awssdk:http-auth-spi)
BuildRequires:  mvn(software.amazon.awssdk:http-client-spi)
BuildRequires:  mvn(software.amazon.awssdk:identity-spi)
BuildRequires:  mvn(software.amazon.awssdk:kms)
BuildRequires:  mvn(software.amazon.awssdk:metrics-spi)
BuildRequires:  mvn(software.amazon.awssdk:netty-nio-client)
BuildRequires:  mvn(software.amazon.awssdk:profiles)
BuildRequires:  mvn(software.amazon.awssdk:regions)
BuildRequires:  mvn(software.amazon.awssdk:s3)
BuildRequires:  mvn(software.amazon.awssdk:s3-transfer-manager)
BuildRequires:  mvn(software.amazon.awssdk:sdk-core)
BuildRequires:  mvn(software.amazon.awssdk:sts)
BuildRequires:  mvn(software.amazon.awssdk:utils)
BuildRequires:  mvn(software.amazon.encryption.s3:amazon-s3-encryption-client-java)
BuildRequires:  mvn(software.amazon.s3.accessgrants:aws-s3-accessgrants-java-plugin)
BuildRequires:  mvn(software.amazon.s3.analyticsaccelerator:analyticsaccelerator-s3)

# The headless JDK supplies the private libjvm.so via the default-java
# alternative. Its unversioned symlink is not an RPM file provide.
%global __requires_exclude ^libjvm[.]so[(]
# Hadoop loads the native libraries from its own installation directory.
%global __provides_exclude_from ^%{hadoop_home}/lib/native/.*[.]so([.].*)?$
Requires:       gawk
Requires:       hostname
Requires:       java-headless
# The common and HDFS class paths also link to the legacy Java runtime.
Requires:       mvn(com.google.protobuf:protobuf-java:2.5.0)
Requires:       procps
%endif

%patchlist
# Downstream: build the native clients without the GoogleTest harness.
2000-skip-hdfs-native-tests.patch
# Downstream: embed the RPM source timestamp in Hadoop's version information.
2001-honor-source-date-epoch.patch
# Downstream: use the Boost.Asio APIs available in the distribution.
2002-update-libhdfspp-for-boost-asio.patch
# Downstream: the HBase-backed timeline server needs the finished Hadoop client.
2003-build-timeline-hbase-separately.patch
# Use the OpenSSL runtime library for native ciphers and secure random.
2004-support-openssl-without-engine.patch
# Adapt both timeline clients and the region observer to HBase 3.
2005-support-hbase-3.patch
# Mockito 5 dispatches varargs according to the public matcher type.
2006-match-path-varargs-with-mockito-5.patch
# Keep resource allocation indices stable with model-owned variables.
2007-register-solver-variables-with-the-model.patch
# Use the SolrJ 10 query and JDK transport APIs.
2008-use-solrj-jdk-client.patch
# Use MethodOrderer.MethodName for the Hadoop test artifacts.
2009-use-junit-method-name-ordering.patch

%description
Apache Hadoop provides the Hadoop Distributed File System, the YARN resource
manager, and MapReduce. This package contains the services, command-line tools,
and native libraries.

%if "%{flavor}" == "timeline-hbase"
%global timeline_dir %{hadoop_home}/share/hadoop/yarn/timelineservice

%package        timeline-hbase
Summary:        HBase storage for the YARN Timeline Service
# The two OBS flavors have independent release counters. Match the installed
# Hadoop build when producing the binary package.
%global hadoop_evr %(v=$(rpm -q --qf '%%{VERSION}-%%{RELEASE}' hadoop) && echo "$v" || echo %{version})
Requires:       %{name} = %{hadoop_evr}

%description    timeline-hbase
HBase client and server integrations and coprocessor artifacts for the YARN
Timeline Service.
%else

%package        devel
Summary:        Native development files for Apache Hadoop
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and static libraries for building native Hadoop and HDFS clients.

%package        client-libs
Summary:        Shaded Apache Hadoop Java client API and runtime
Requires:       mvn(ch.qos.reload4j:reload4j)

%description    client-libs
The Hadoop client API and runtime JARs built by the upstream Hadoop reactor.
The shaded runtime isolates implementation dependencies from client
applications.
%endif

%prep
%autosetup -n hadoop-%{version}-src -p1

# Mockito 5 includes the inline mock maker in mockito-core. Keep the
# dependency in all test fixtures and the shaded minicluster client.
# Include the timeline modules outside the default Maven reactor. The
# parent already manages mockito-core, so do not duplicate its entry.
find . -name pom.xml ! -path ./hadoop-project/pom.xml -exec sed -i \
    -e 's|<artifactId>mockito-inline</artifactId>|<artifactId>mockito-core</artifactId>|g' \
    -e 's|<artifact>org.mockito:mockito-inline</artifact>|<artifact>org.mockito:mockito-core</artifact>|g' {} +

# The examples and JDBC tests use the driver and Server from the modular
# HyperSQL jar. Use the same artifact in dependency management and consumers.
%pom_xpath_remove -r "pom:dependency[pom:groupId='org.hsqldb' and pom:artifactId='hsqldb']/pom:classifier[.='jdk8']"

# Hadoop and Jetty 9 use the javax.servlet namespace of Servlet 4.
# The default jakarta.servlet-api has used jakarta.servlet since Servlet 5.
%pom_change_dep jakarta.servlet:jakarta.servlet-api javax.servlet:javax.servlet-api:any hadoop-project
%pom_xpath_set -r "pom:dependency[pom:artifactId='jakarta.servlet-api']/pom:groupId" javax.servlet
%pom_xpath_set -r "pom:dependency[pom:groupId='javax.servlet']/pom:artifactId[text()='jakarta.servlet-api']" javax.servlet-api

# NodeManager declares the same test dependency twice in Hadoop 3.5.0.
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:groupId='org.mockito' and pom:artifactId='mockito-junit-jupiter'][2]" \
    hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server/hadoop-yarn-server-nodemanager

# The upstream client POM declares a prefix but uses unprefixed elements.
sed -i 's|<project xmlns:pom=|<project xmlns=|' hadoop-yarn-project/hadoop-yarn/hadoop-yarn-client/pom.xml

%if "%{flavor}" == "timeline-hbase"
# The HBase adapter builds against released Hadoop and HBase RPMs.
hbase_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.hbase:hbase-client)')"
%pom_xpath_set pom:properties/pom:hbase.version "$hbase_version" hadoop-project
timeline=hadoop-yarn-server-timelineservice-hbase
# HBaseTestingUtility inherits its ZooKeeper and common test facilities
# from the two corresponding classifier JARs.
for module in hbase-common hbase-zookeeper; do
    %pom_add_dep org.apache.hbase:"$module":any:test \
        "hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server/$timeline-tests" \
        '<classifier>tests</classifier>'
done
# The current Assembly plugin expects a list of descriptors.
%pom_xpath_replace "pom:execution[pom:id='create-coprocessor-jar']/pom:configuration/pom:descriptor" \
    '<descriptors><descriptor>src/assembly/coprocessor.xml</descriptor></descriptors>' \
    "hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server/$timeline/$timeline-server/$timeline-server-2"
%else
# Retain test fixtures required by downstream clients and run the
# server integration suites only when tests are enabled.
python3 %{SOURCE7}
# Plugin Tools 3.16 no longer infers prefixes from plural artifact IDs.
# Preserve the prefix in the published hadoop-maven-plugins descriptor.
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-plugin-plugin']" \
    '<configuration><goalPrefix>hadoops</goalPrefix></configuration>' hadoop-maven-plugins
# Select the AssertJ Iterable overload with the system AssertJ API.
sed -i 's|final Set<E> enumSet = parseEnumSet(|final Iterable<E> enumSet = parseEnumSet(|' \
    hadoop-common-project/hadoop-common/src/test/java/org/apache/hadoop/util/TestConfigurationHelper.java
%pom_add_dep org.apache.commons:commons-lang3:any:test hadoop-common-project/hadoop-auth
%pom_add_dep commons-lang:commons-lang:any:test hadoop-hdfs-project/hadoop-hdfs
%pom_change_dep org.mockito:mockito-all org.mockito:mockito-core:any:test hadoop-cloud-storage-project/hadoop-huaweicloud

# Build S3A against the individual AWS SDK modules and the same unshaded
# Apache HttpClient used by the SDK's Apache transport.
aws=hadoop-tools/hadoop-aws
%pom_change_dep software.amazon.awssdk:bundle software.amazon.awssdk:s3:any "$aws"
for module in apache-client arns auth aws-core http-auth-aws http-auth-spi http-client-spi \
              identity-spi kms metrics-spi netty-nio-client profiles regions s3-transfer-manager \
              sdk-core sts utils; do
    %pom_add_dep software.amazon.awssdk:"$module":any "$aws"
done
%pom_add_dep software.amazon.s3.accessgrants:aws-s3-accessgrants-java-plugin:any "$aws"
%pom_add_dep org.apache.httpcomponents:httpclient "$aws"
# S3A expects the client-side encryption library on the user class path.
# Add it to the distribution only. Hadoop's dependency management excludes
# the transitive SDK so the connector and encryption use the same SDK JARs.
%pom_add_dep software.amazon.encryption.s3:amazon-s3-encryption-client-java::runtime \
    hadoop-cloud-storage-project/hadoop-cloud-storage-dist
sed -i 's/software\.amazon\.awssdk\.thirdparty\.org\.apache\.http/org.apache.http/' \
    "$aws/src/main/java/org/apache/hadoop/fs/s3a/impl/ConfigureShadedAWSSocketFactory.java" \
    "$aws/src/test/java/org/apache/hadoop/fs/s3a/TestS3AExceptionTranslation.java"

# Hadoop Common uses reload4j. Keep the additional SLF4J binding from
# the AWS class path out of the shared distribution directory.
sed -i '/<excludes>/a\        <exclude>org.apache.logging.log4j:log4j-slf4j-impl</exclude>' \
    hadoop-assemblies/src/main/resources/assemblies/hadoop-cloud-storage.xml

# The standalone benchmark unpacks dnsjava, including the resolver SPI
# whose implementation is under META-INF/versions/18.
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-assembly-plugin']/pom:configuration/pom:archive" \
    '<manifestEntries><Multi-Release>true</Multi-Release></manifestEntries>' hadoop-tools/hadoop-benchmark

# Only the JVM component of JNI is required by the native libraries.
sed -i 's/find_package(JNI REQUIRED)/find_package(JNI REQUIRED COMPONENTS JVM)/' \
    hadoop-common-project/hadoop-common/HadoopJNI.cmake

# dist-copynativelibs only installs libhdfs and libhdfspp. The standalone
# C++ examples, tools and tests are not part of the Hadoop distribution.
%pom_xpath_inject "pom:execution[pom:id='cmake-compile']/pom:configuration/pom:vars" '<BUILD_TESTING>OFF</BUILD_TESTING><HDFSPP_LIBRARY_ONLY>ON</HDFSPP_LIBRARY_ONLY>' hadoop-hdfs-project/hadoop-hdfs-native-client

# Resolve the unshaded library through the system default.
%pom_xpath_set pom:properties/pom:guava.version any hadoop-project

# The WildFly package already contains the provider and the matching JNI
# library. The combined upstream artifact also bundles foreign binaries.
%pom_change_dep org.wildfly.openssl:wildfly-openssl org.wildfly.openssl:wildfly-openssl-java:any \
    hadoop-tools/{hadoop-aws,hadoop-azure,hadoop-azure-datalake}

# The 2.5 bindings call hashLong and hashBoolean removed from GeneratedMessage.
# Downstream builds also consume the Hadoop test JAR, including the RPC services.
common_src=hadoop-common-project/hadoop-common/src
%{_libexecdir}/protobuf-2/protoc -I"$common_src/main/proto" \
    --java_out="$common_src/main/proto2-generated" "$common_src/main/proto/ProtobufRpcEngine.proto"
%{_libexecdir}/protobuf-2/protoc -I"$common_src/test/proto" \
    --java_out="$common_src/test/proto2-generated" "$common_src"/test/proto/*_legacy.proto

# Use protoc and the gRPC generator built for the host. The CSI build-helper
# execution registers this directory as a source root in generate-sources.
yarn=hadoop-yarn-project/hadoop-yarn
# RMAppManager imports StringUtils directly. The class must not
# rely on transitive dependencies for Commons Lang.
%pom_add_dep commons-lang:commons-lang "$yarn/hadoop-yarn-server/hadoop-yarn-server-resourcemanager"
csi="$yarn/hadoop-yarn-csi"
%pom_remove_plugin io.github.ascopes:protobuf-maven-plugin "$csi"
%pom_add_dep javax.annotation:javax.annotation-api::provided "$csi"
mkdir -p "$csi/target/generated-sources/protobuf/java"
%{_libexecdir}/protobuf-25/protoc -I"$csi/src/main/proto" -I%{protobuf_home}/include \
    --plugin=protoc-gen-grpc-java=%{_bindir}/protoc-gen-grpc-java \
    --java_out="$csi/target/generated-sources/protobuf/java" \
    --grpc-java_out="$csi/target/generated-sources/protobuf/java" \
    "$csi"/src/main/proto/*.proto

# Supply the application catalog WAR with its locked browser dependencies.
# The source release includes both versions of bootstrap-hadoop.js.
catalog="$yarn/hadoop-yarn-applications/hadoop-yarn-applications-catalog/hadoop-yarn-applications-catalog-webapp"
%pom_remove_plugin :frontend-maven-plugin "$catalog"
%pom_remove_plugin :yuicompressor-maven-plugin "$catalog"
%pom_remove_plugin :phantomjs-maven-plugin "$catalog"
%pom_remove_plugin :jasmine-maven-plugin "$catalog"
# The JDK removed the endorsed standards override mechanism in Java 9.
%pom_xpath_remove "pom:compilerArguments[pom:endorseddirs]" "$catalog"
%pom_xpath_remove "pom:execution[pom:configuration/pom:artifactItems/pom:artifactItem/pom:artifactId='javaee-endorsed-api']" "$catalog"
vendor="$catalog/target/generated-sources/vendor"
mkdir -p catalog-licenses "$vendor"/{angular,angular-route,bootstrap,jquery,roboto-fontface}
tar -xf %{SOURCE2} --strip-components=1 -C "$vendor/angular" package/angular.min.js
tar -xf %{SOURCE3} --strip-components=1 -C "$vendor/angular-route" package/angular-route.min.js
tar -xf %{SOURCE4} --strip-components=1 -C "$vendor/bootstrap" package/dist
tar -xf %{SOURCE5} --strip-components=1 -C "$vendor/jquery" package/dist/jquery.min.js
tar -xf %{SOURCE6} --strip-components=1 -C "$vendor/roboto-fontface" package/fonts/roboto/Roboto-Regular.woff
tar -xOf %{SOURCE2} package/LICENSE.md > catalog-licenses/angular
tar -xOf %{SOURCE3} package/LICENSE.md > catalog-licenses/angular-route
tar -xOf %{SOURCE4} package/LICENSE > catalog-licenses/bootstrap
tar -xOf %{SOURCE5} package/LICENSE.txt > catalog-licenses/jquery
tar -xOf %{SOURCE6} package/LICENSE > catalog-licenses/roboto-fontface
%endif

# POMs for the optional JavaScript UIs are retained. Their npm profiles are
# inactive in the RPM build.
%pom_remove_plugin -r :maven-checkstyle-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-site-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :license-maven-plugin
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin -r :dependency-check-maven

# HDFS imports only SuppressFBWarnings. The YARN CLI imports the
# reader and terminal APIs supplied as separate modules by JLine.
%pom_change_dep com.google.code.findbugs:findbugs com.google.code.findbugs:findbugs-annotations:any:provided hadoop-hdfs-project/hadoop-hdfs
%pom_change_dep org.jline:jline org.jline:jline-reader:any hadoop-yarn-project/hadoop-yarn/hadoop-yarn-client
%pom_add_dep org.jline:jline-terminal hadoop-yarn-project/hadoop-yarn/hadoop-yarn-client

# The packaged XML libraries also include RELAX utilities. Relocate them
# in the client runtime along with the other private XML implementation.
%pom_xpath_inject "pom:configuration/pom:relocations" '
  <relocation>
    <pattern>jp/gr/xml/</pattern>
    <shadedPattern>${shaded.dependency.prefix}.jp.gr.xml.</shadedPattern>
  </relocation>' hadoop-client-modules/hadoop-client-runtime

# The system SQL Server driver and the Jakarta JSON libraries include
# private packages not covered by MiniCluster's original relocations.
%pom_xpath_inject "pom:configuration/pom:relocations" '
  <relocation>
    <pattern>mssql/</pattern>
    <shadedPattern>${shaded.dependency.prefix}.mssql.</shadedPattern>
  </relocation>
  <relocation>
    <pattern>jakarta/json/</pattern>
    <shadedPattern>${shaded.dependency.prefix}.jakarta.json.</shadedPattern>
  </relocation>' hadoop-client-modules/hadoop-client-minicluster

# These integration tests use exec:exec instead of the test runner.
# Keep both modules and make them honor the same test switch.
%pom_xpath_inject "pom:execution[pom:id='check-jar-contents']/pom:configuration" \
    '<skip>${skipTests}</skip>' hadoop-client-modules/hadoop-client-check{,-test}-invariants

# The distribution needs its main JAR at prepare-package time. Move
# Maven's default execution there so it does not attach the JAR twice.
%pom_xpath_set -r "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:executions/pom:execution/pom:id[.='prepare-jar']" default-jar

# Inherit the early executions in JAR modules only. Executing jar:jar
# on the parent would replace its POM with an empty archive.
jar_plugin=$(xmllint --xpath '//*[local-name()="plugin" and *[local-name()="artifactId"]="maven-jar-plugin"]' hadoop-project-dist/pom.xml)
%pom_remove_plugin :maven-jar-plugin hadoop-project-dist
%pom_xpath_inject pom:project/pom:build "<pluginManagement><plugins>$jar_plugin</plugins></pluginManagement>" hadoop-project-dist

# DistributedShell adds an early main JAR only for its integration tests.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:executions/pom:execution[pom:phase='test-compile' and pom:goals/pom:goal='jar']" hadoop-yarn-project/hadoop-yarn/hadoop-yarn-applications/hadoop-yarn-applications-distributedshell

# The remote-resources goal loads Hadoop's LICENSE and NOTICE bundle by
# name. Build that module before the first consumer in the same reactor.
sed -i -e '/<module>hadoop-build-tools<\/module>/d' \
    -e '/<module>hadoop-project<\/module>/i\    <module>hadoop-build-tools</module>' pom.xml

# Both builds start at the reactor root. Maven exposes that directory
# before the highest-basedir goal would run.
%pom_remove_plugin :directory-maven-plugin hadoop-project
%pom_xpath_inject pom:project/pom:properties '<repo.root>${maven.multiModuleProjectDirectory}</repo.root>' hadoop-project

# Use the installed compiler and apply the same platform classifier to Netty.
%pom_xpath_remove "pom:build/pom:extensions/pom:extension[pom:artifactId='os-maven-plugin']" hadoop-project
%pom_xpath_replace "pom:plugin[pom:groupId='org.xolstice.maven.plugins']/pom:configuration/pom:protocArtifact" \
    '<protocExecutable>${protoc.path}</protocExecutable>' hadoop-project

%build -p
%if "%{flavor}" == "timeline-hbase"
%mvn_package :hadoop-yarn-server-timelineservice-hbase-server-2:jar:coprocessor: timeline-hbase
%mvn_package ':hadoop-yarn-server-timelineservice-hbase*' timeline-hbase

%install -a
# Match hadoop-yarn-dist.xml so bin/yarn locates the backend and coprocessor.
timeline=%{buildroot}%{timeline_dir}
module=hadoop-yarn-server-timelineservice-hbase
artifacts=%{buildroot}%{_javadir}/%{name}
install -d "$timeline"/{lib,test}
for part in client common; do
    ln -sr "$artifacts/$module-$part.jar" "$timeline/$module-$part-%{version}.jar"
done
ln -sr "$artifacts/$module-server-2-coprocessor.jar" "$timeline/$module-coprocessor-%{version}.jar"
ln -sr "$artifacts/$module-tests.jar" "$timeline/test/$module-tests-%{version}.jar"
ln -sr "$artifacts/$module-tests-tests.jar" "$timeline/test/$module-tests-%{version}-tests.jar"

# Common and YARN already supply the shared libraries. Use HBase's shaded
# client here to keep the unshaded server dependencies off the YARN path.
for coordinate in org.apache.hbase:hbase-shaded-client-byo-hadoop org.jruby.jcodings:jcodings; do
    jar=$(find-jar "$coordinate")
    ln -sr "%{buildroot}$jar" "$timeline/lib/${jar##*/}"
done

%files timeline-hbase -f .mfiles-timeline-hbase
%doc README.txt
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/
%{timeline_dir}/*-hbase-*.jar
%{timeline_dir}/lib/*.jar
%{timeline_dir}/test/
%else
# Downstream consumers resolve test fixtures by classifier.
%mvn_package 'org.apache.hadoop:*:jar:tests:' __default
%set_build_flags
export JAVA_HOME=%{java_home}
export PROTOBUF_HOME=%{protobuf_home}
export HADOOP_PROTOC_PATH=%{_libexecdir}/protobuf-25/protoc
export PATH=%{protobuf_home}/bin:$PATH
export CMAKE_POLICY_VERSION_MINIMUM=3.5

# The MAWO binary tarball duplicates the installed application JAR.
%mvn_package :hadoop-yarn-applications-mawo-core:tar.gz:bin: __noinstall
%mvn_package :hadoop-benchmark:jar:uber: __default

# XMvn's base repository handles JARs and POMs. Keep both upstream WARs
# installable with their own Maven coordinates.
%mvn_config repositories '
  <repository>
    <id>hadoop-war</id>
    <type>jpp</type>
    <properties><root>usr/share/java</root></properties>
    <filter><equals><extension/><string>war</string></equals></filter>
  </repository>
  <repository>
    <id>install</id>
    <type>compound</type>
    <configuration>
      <repositories>
        <repository>base-install</repository>
        <repository>hadoop-war</repository>
      </repositories>
    </configuration>
  </repository>'
%mvn_package :hadoop-client-api client-libs
%mvn_package :hadoop-client-runtime client-libs
%mvn_package :hadoop-client-minicluster client-libs

%install -a
distribution=hadoop-dist/target/hadoop-%{version}
install -d %{buildroot}%{hadoop_home}/etc %{buildroot}%{_bindir} \
    %{buildroot}%{_sysconfdir}/hadoop
cp -a "$distribution"/{bin,include,lib,libexec,sbin,share} %{buildroot}%{hadoop_home}/
cp -a "$distribution/etc/hadoop/." %{buildroot}%{_sysconfdir}/hadoop/
ln -rs %{buildroot}%{_sysconfdir}/hadoop %{buildroot}%{hadoop_home}/etc/hadoop

find %{buildroot}%{hadoop_home} %{buildroot}%{_sysconfdir}/hadoop \
    -type f -name '*.cmd' -delete
hadoop_root=%{buildroot}%{hadoop_home}
sed -i '1s|^#!/usr/bin/env bash$|#!/bin/bash|' "$hadoop_root"/bin/{hadoop,hdfs,mapred,yarn}
find "$hadoop_root/sbin" "$hadoop_root/share/hadoop/tools" -type f -name '*.sh' \
    -exec sed -i '1s|^#!/usr/bin/env bash$|#!/bin/bash|' {} +
# Hadoop sources the configuration and classpath helpers into the caller.
sed -i '1{/^#!/d;}' %{buildroot}%{_sysconfdir}/hadoop/{httpfs,kms}-env.sh
sed -i 's|^# export JAVA_HOME=$|export JAVA_HOME="${JAVA_HOME:-%{java_home}}"|' \
    %{buildroot}%{_sysconfdir}/hadoop/hadoop-env.sh
find "$hadoop_root/libexec" -type f \( -name '*.sh' -o -name '*.sh.example' \) \
    -exec sed -i '1{/^#!/d;}' {} + -exec chmod 0644 {} +
chmod 0644 "$hadoop_root"/sbin/FederationStateStore/*/*.sql \
    "$hadoop_root/share/hadoop/yarn/yarn-service-examples/appcatalog/appcatalog.json"

# Keep the native code from the distribution's fat LTO objects in the archives.
for archive in "$hadoop_root"/lib/native/*.a; do
    objcopy --remove-section='.gnu.lto_*' "$archive"
done

# The upstream client bundle is installed through XMvn into its own subpackage.
if test -d %{buildroot}%{hadoop_home}/share/hadoop/client; then
    find %{buildroot}%{hadoop_home}/share/hadoop/client -type f -name '*.jar' -delete
fi
share=%{buildroot}%{hadoop_home}/share/hadoop
%mvn_subst "$share"

# XMvn substitution otherwise maps a tests classifier to the main JAR.
find "$share" -name 'hadoop-*-%{version}-tests.jar' | while read -r jar; do
    module=$(basename "$jar" '-%{version}-tests.jar')
    fixture=%{buildroot}%{_javadir}/%{name}/$module-tests.jar
    test -f "$fixture"
    ln -srf "$fixture" "$jar"
done
find "$share" -type l \( -name '*.jar' -o -name '*.war' \) | while read -r jar; do
    target=$(readlink "$jar")
    case "$target" in
        %{_prefix}/*) ln -srf "%{buildroot}$target" "$jar" ;;
    esac
done

sed -e 's|@JAVA_HOME@|%{java_home}|g' -e 's|@HADOOP_HOME@|%{hadoop_home}|g' \
    %{SOURCE1} > hadoop-launcher
for command in hadoop hdfs mapred yarn; do
    install -m 0755 hadoop-launcher "%{buildroot}%{_bindir}/$command"
done

%files -f .mfiles
%doc README.txt
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/ catalog-licenses/
%config(noreplace) %{_sysconfdir}/hadoop/
%{_bindir}/hadoop
%{_bindir}/hdfs
%{_bindir}/mapred
%{_bindir}/yarn
%{hadoop_home}/
%exclude %{hadoop_home}/include/
%exclude %{hadoop_home}/lib/native/*.a

%files devel
%license LICENSE.txt NOTICE.txt
%{hadoop_home}/include/
%{hadoop_home}/lib/native/*.a

%files client-libs -f .mfiles-client-libs
%license LICENSE-binary NOTICE-binary licenses-binary/
%endif

%changelog
%autochangelog
