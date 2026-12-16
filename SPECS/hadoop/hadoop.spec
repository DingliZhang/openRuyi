# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hadoop_home     %{_libexecdir}/hadoop
%global protobuf_home   %{_libdir}/protobuf-25
%global avro_version    1.11.5
%global hbase_version   2.6.7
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
%if "%{flavor}" == "timeline-hbase"
BuildArch:      noarch
%endif
BuildSystem:    maven

# Downstream: build the native clients without the GoogleTest harness.
Patch0:         2000-skip-hdfs-native-tests.patch
# Downstream: embed the RPM source timestamp in Hadoop's version information.
Patch1:         2001-honor-source-date-epoch.patch
# Downstream: use the Boost.Asio APIs available in the distribution.
Patch2:         2002-update-libhdfspp-for-boost-asio.patch
# Use the OpenSSL runtime library for native ciphers and secure random.
Patch3:         2004-support-openssl-without-engine.patch

%if "%{flavor}" == "timeline-hbase"
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :hadoop-yarn-server-timelineservice-hbase,:hadoop-yarn-server-timelineservice-hbase-common,:hadoop-yarn-server-timelineservice-hbase-client,:hadoop-yarn-server-timelineservice-hbase-server,:hadoop-yarn-server-timelineservice-hbase-server-2

BuildRequires:  hadoop = %{version}
BuildRequires:  java-devel
BuildRequires:  javapackages-tools
BuildRequires:  libxml2
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(io.opentelemetry.semconv:opentelemetry-semconv)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-context)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.hbase:hbase-client)
BuildRequires:  mvn(org.apache.hbase:hbase-common)
BuildRequires:  mvn(org.apache.hbase:hbase-server)
BuildRequires:  mvn(org.apache.hbase:hbase-shaded-client-byo-hadoop)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.jruby.jcodings:jcodings)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)
%else
# Hadoop's non-x86_64 profile selects the tagged legacy Protobuf 2.5 Java
# sources on every architecture. Native code still uses the target CPU.
# Compile and package the upstream test fixtures used by downstream projects.
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Pdist,native,non-x86_64,!x86_64
BuildOption(build):  -Dtar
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
BuildRequires:  java-devel
BuildRequires:  libxml2
BuildRequires:  maven-local
BuildRequires:  make
BuildRequires:  protobuf-25-devel
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(libtirpc)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(snappy)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  mvn(at.yawk.lz4:lz4-java)
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-base)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-jaxb-annotations)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:findbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.inject.extensions:guice-servlet)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(com.googlecode.json-simple:json-simple)
BuildRequires:  mvn(com.jcraft:jsch)
BuildRequires:  mvn(com.microsoft.sqlserver:mssql-jdbc)
BuildRequires:  mvn(com.nimbusds:nimbus-jose-jwt)
BuildRequires:  mvn(com.zaxxer:HikariCP)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-daemon:commons-daemon)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(commons-net:commons-net)
BuildRequires:  mvn(de.ruedigermoeller:fst)
BuildRequires:  mvn(dnsjava:dnsjava)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core:3.2.4)
BuildRequires:  mvn(io.netty:netty-all)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport-native-epoll::linux-%{_target_cpu}:)
BuildRequires:  mvn(io.swagger:swagger-annotations)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.json:jakarta.json-api)
BuildRequires:  mvn(jakarta.servlet.jsp:jakarta.servlet.jsp-api)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(javax.cache:cache-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(net.jodah:failsafe)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.avro:avro:%{avro_version})
BuildRequires:  mvn(org.apache.avro:avro-maven-plugin:%{avro_version})
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-csv)
BuildRequires:  mvn(org.apache.commons:commons-configuration2)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.curator:curator-client)
BuildRequires:  mvn(org.apache.curator:curator-framework)
BuildRequires:  mvn(org.apache.curator:curator-recipes)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-guava)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-protobuf_3_25)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.kerby:kerb-core)
BuildRequires:  mvn(org.apache.kerby:kerb-simplekdc)
BuildRequires:  mvn(org.apache.kerby:kerb-util)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.eclipse.jetty.websocket:javax-websocket-server-impl)
BuildRequires:  mvn(org.eclipse.jetty.websocket:websocket-client)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util-ajax)
BuildRequires:  mvn(org.eclipse.jetty:jetty-webapp)
BuildRequires:  mvn(org.eclipse.persistence:org.eclipse.persistence.moxy)
BuildRequires:  mvn(org.ehcache:ehcache)
BuildRequires:  mvn(org.fusesource.leveldbjni:leveldbjni-all)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet)
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet-core)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-client)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-common)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-server)
BuildRequires:  mvn(org.glassfish.jersey.inject:jersey-hk2)
BuildRequires:  mvn(org.glassfish.jersey.media:jersey-media-json-jettison)
BuildRequires:  mvn(org.glassfish:javax.json)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.hsqldb:hsqldb)
BuildRequires:  mvn(org.jsonschema2pojo:jsonschema2pojo-core)
BuildRequires:  mvn(org.jsonschema2pojo:jsonschema2pojo-maven-plugin)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-terminal)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.mockito:mockito-inline)
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.ojalgo:ojalgo)
BuildRequires:  mvn(org.slf4j:jul-to-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-reload4j)
BuildRequires:  mvn(org.wildfly.openssl:wildfly-openssl-java)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)

# The headless JDK supplies the private libjvm.so via the default-java
# alternative. Its unversioned symlink is not an RPM file provide.
%global __requires_exclude ^libjvm[.]so[(]
Requires:       gawk
Requires:       hostname
Requires:       java-headless
Requires:       procps
%endif

%description
Apache Hadoop provides the Hadoop Distributed File System, the YARN resource
manager, and MapReduce. This package contains the services, command-line tools,
and native libraries.

%if "%{flavor}" == "timeline-hbase"
%global timeline_dir %{hadoop_home}/share/hadoop/yarn/timelineservice

%package        timeline-hbase
Summary:        HBase storage for the YARN Timeline Service
Requires:       %{name} = %{version}
Requires:       mvn(io.opentelemetry.semconv:opentelemetry-semconv)
Requires:       mvn(io.opentelemetry:opentelemetry-api)
Requires:       mvn(io.opentelemetry:opentelemetry-context)

%description    timeline-hbase
HBase client and server integrations and coprocessor artifacts for the YARN
Timeline Service.
%else

%package        client-libs
Summary:        Shaded Apache Hadoop Java client API and runtime
Requires:       mvn(ch.qos.reload4j:reload4j)
Requires:       mvn(commons-logging:commons-logging)
Requires:       mvn(org.slf4j:slf4j-api)

%description    client-libs
The Hadoop client API and runtime JARs built by the upstream Hadoop reactor.
The shaded runtime isolates implementation dependencies from client
applications.
%endif

%prep
%autosetup -n hadoop-%{version}-src -p1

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
%pom_xpath_set pom:properties/pom:hbase.version %{hbase_version} hadoop-project
# The current Assembly plugin expects a list of descriptors.
timeline=hadoop-yarn-server-timelineservice-hbase
%pom_xpath_replace "pom:execution[pom:id='create-coprocessor-jar']/pom:configuration/pom:descriptor" \
    '<descriptors><descriptor>src/assembly/coprocessor.xml</descriptor></descriptors>' \
    "hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server/$timeline/$timeline-server/$timeline-server-2"
%else
# Only the JVM component of JNI is required by the native libraries.
sed -i 's/find_package(JNI REQUIRED)/find_package(JNI REQUIRED COMPONENTS JVM)/' \
    hadoop-common-project/hadoop-common/HadoopJNI.cmake

# dist-copynativelibs only installs libhdfs and libhdfspp. The standalone
# C++ examples, tools and tests are not part of the Hadoop distribution.
%pom_xpath_inject "pom:execution[pom:id='cmake-compile']/pom:configuration/pom:vars" '<BUILD_TESTING>OFF</BUILD_TESTING><HDFSPP_LIBRARY_ONLY>ON</HDFSPP_LIBRARY_ONLY>' hadoop-hdfs-project/hadoop-hdfs-native-client

# Resolve the unshaded library through the system default.
%pom_xpath_set pom:properties/pom:guava.version any hadoop-project

# Hive and the Hadoop client consume the MiniCluster fixtures. Compile
# those entry points and their helpers without the ZooKeeper integration
# suites or their external test harnesses. Keep the ZooKeeper runtime.
%pom_xpath_remove "pom:dependency[pom:scope='test' and starts-with(pom:groupId,'org.apache.directory.')]" hadoop-common-project/hadoop-auth
# Embedded SSH, FTP and HTTP servers and the native TLS test provider
# are not used by the MiniCluster entry points.
%pom_xpath_remove -r "pom:dependency[pom:scope='test' and (pom:groupId='org.apache.sshd' or pom:groupId='org.apache.ftpserver' or pom:groupId='org.mock-server' or pom:artifactId='wildfly-openssl' or pom:artifactId='mockwebserver3-junit5' or pom:artifactId='kotlin-stdlib-jdk8' or pom:artifactId='derby' or pom:artifactId='jsonassert')]"
%pom_xpath_remove -r "pom:dependency[pom:scope='test' and pom:artifactId='system-rules']"
%pom_remove_dep -r :jersey-test-framework-core
%pom_remove_dep -r :jersey-test-framework-provider-jetty
# Spark uses the shaded MiniCluster only in its YARN test suite.
# Retain the unshaded cluster components required by Hive.
%pom_disable_module hadoop-client-minicluster hadoop-client-modules
for module in hadoop-client-check-invariants hadoop-client-check-test-invariants hadoop-client-integration-tests; do
    %pom_disable_module "$module" hadoop-client-modules
    %pom_remove_dep org.apache.hadoop:"$module" hadoop-dist
done
%pom_remove_dep -r org.apache.curator:curator-test
%pom_xpath_remove -r "pom:dependency[pom:groupId='org.apache.zookeeper' and pom:artifactId='zookeeper' and pom:type='test-jar']"
%pom_xpath_inject "pom:build/pom:pluginManagement/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" '
  <testIncludes>
    <testInclude>**/MiniDFSCluster.java</testInclude>
    <testInclude>**/MiniMR*Cluster*.java</testInclude>
    <testInclude>**/MiniYARNCluster.java</testInclude>
    <testInclude>**/MiniDFSNNTopology.java</testInclude>
    <testInclude>**/GenericTestUtils.java</testInclude>
    <testInclude>**/DataNodeTestUtils.java</testInclude>
    <testInclude>**/SimulatedFSDataset.java</testInclude>
    <testInclude>**/FakeTimer.java</testInclude>
    <testInclude>**/JarFinder.java</testInclude>
    <testInclude>**/KeyStoreTestUtil.java</testInclude>
    <testInclude>**/MetricsAsserts.java</testInclude>
    <testInclude>**/ServerSocketUtil.java</testInclude>
    <testInclude>**/StaticMapping.java</testInclude>
    <testInclude>**/TemporarySocketDirectory.java</testInclude>
    <testInclude>**/Whitebox.java</testInclude>
  </testIncludes>'

# Keep the binary layout in sync with the modules built above and below.
sed -i -e '/^run cp .*hadoop-client-minicluster/d' \
    -e '/^run copy .*hadoop-cloud-storage-dist/d' dev-support/bin/dist-layout-stitching

# The example web application and benchmark harnesses are not distributed.
%pom_disable_module hadoop-auth-examples hadoop-common-project
%pom_disable_module hadoop-benchmark hadoop-tools
%pom_disable_module hadoop-compat-bench hadoop-tools

# Optional cloud connectors and the HBase timeline storage use their own
# dependency sets. The main reactor keeps the HDFS and YARN servers and clients.
%pom_disable_module hadoop-cloud-storage-project
for module in hadoop-aliyun hadoop-aws hadoop-azure hadoop-azure-datalake hadoop-kafka hadoop-openstack; do
    %pom_disable_module "$module" hadoop-tools
done

%pom_remove_dep org.apache.hadoop:hadoop-kafka hadoop-tools/hadoop-tools-dist
yarn_dir=hadoop-yarn-project/hadoop-yarn
server_dir="$yarn_dir/hadoop-yarn-server"
for module in hadoop-yarn-server-timelineservice-hbase hadoop-yarn-server-timelineservice-hbase-tests hadoop-yarn-server-timelineservice-documentstore; do
    %pom_disable_module "$module" "$server_dir"
done
for artifact in hadoop-yarn-server-timelineservice-hbase-client hadoop-yarn-server-timelineservice-hbase-tests hadoop-yarn-server-timelineservice-hbase-server-2 hadoop-yarn-server-timelineservice-documentstore; do
    %pom_remove_dep org.apache.hadoop:"$artifact" hadoop-yarn-project
done

# The standalone application catalog WAR and Docker image require
# a Solr server. They are separate from the YARN service client and API.
%pom_disable_module hadoop-yarn-applications-catalog "$yarn_dir/hadoop-yarn-applications"
%pom_remove_dep :hadoop-yarn-applications-catalog-webapp hadoop-yarn-project

# MiniYARNCluster only needs a configuration key from the ResourceManager
# integration suite. Keep that key without pulling in its mock servers.
sed -i -e '/^import static .*TestResourceProfiles.TEST_CONF_RESET_RESOURCE_TYPES;/d' \
    -e 's/getBoolean(TEST_CONF_RESET_RESOURCE_TYPES,/getBoolean("yarn.test.reset-resource-types",/' \
    "$server_dir"/hadoop-yarn-server-tests/src/test/java/org/apache/hadoop/yarn/server/MiniYARNCluster.java

# The CSI module uses a separate gRPC code generator and native closure.
%pom_disable_module hadoop-yarn-csi "$yarn_dir"
%pom_remove_dep org.apache.hadoop:hadoop-yarn-csi hadoop-yarn-project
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

# The distribution's shaded Guava leaves annotation APIs external.
%pom_add_dep org.checkerframework:checker-qual::provided hadoop-hdfs-project/hadoop-hdfs-rbf
sed -i 's/import org.apache.hadoop.thirdparty.org.checkerframework\./import org.checkerframework./' \
    hadoop-hdfs-project/hadoop-hdfs-rbf/src/main/java/org/apache/hadoop/hdfs/server/federation/router/RouterRpcServer.java

# The two API-diff doclets are only used by the optional docs profile.
annotations=hadoop-common-project/hadoop-annotations
%pom_remove_dep io.github.zhtttylz:jdiff "$annotations"
rm "$annotations"/src/main/java/org/apache/hadoop/classification/tools/*JDiffDoclet.java

# The packaged XML libraries also include RELAX utilities. Relocate them
# in the client runtime along with the other private XML implementation.
%pom_xpath_inject "pom:configuration/pom:relocations" '
  <relocation>
    <pattern>jp/gr/xml/</pattern>
    <shadedPattern>${shaded.dependency.prefix}.jp.gr.xml.</shadedPattern>
  </relocation>' hadoop-client-modules/hadoop-client-runtime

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
install -d "$timeline"/lib
for part in client common; do
    ln -sr "$artifacts/$module-$part.jar" "$timeline/$module-$part-%{version}.jar"
done
ln -sr "$artifacts/$module-server-2-coprocessor.jar" "$timeline/$module-coprocessor-%{version}.jar"

# Common and YARN already supply the shared libraries. Use HBase's shaded
# client here to keep the unshaded server dependencies off the YARN path.
for coordinate in org.apache.hbase:hbase-shaded-client-byo-hadoop org.jruby.jcodings:jcodings \
                  io.opentelemetry:opentelemetry-api io.opentelemetry:opentelemetry-context \
                  io.opentelemetry.semconv:opentelemetry-semconv; do
    jar=$(find-jar "$coordinate")
    ln -sr "%{buildroot}$jar" "$timeline/lib/${jar##*/}"
done

%files timeline-hbase -f .mfiles-timeline-hbase
%doc README.txt
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/
%{timeline_dir}/*-hbase-*.jar
%{timeline_dir}/lib/
%else
# Package just the four JARs referenced by hadoop-minicluster.
for module in hadoop-common hadoop-hdfs hadoop-yarn-server-tests hadoop-mapreduce-client-jobclient; do
    %mvn_package "org.apache.hadoop:$module:jar:tests:" __default
done
%mvn_package 'org.apache.hadoop:*:jar:tests:' __noinstall
%set_build_flags
export JAVA_HOME=%{java_home}
export PROTOBUF_HOME=%{protobuf_home}
export HADOOP_PROTOC_PATH=%{_libexecdir}/protobuf-25/protoc
export PATH=%{protobuf_home}/bin:$PATH
export CMAKE_POLICY_VERSION_MINIMUM=3.5

# The MAWO binary tarball duplicates the installed application JAR.
%mvn_package :hadoop-yarn-applications-mawo-core:tar.gz:bin: __noinstall
%mvn_package :hadoop-client-api client-libs
%mvn_package :hadoop-client-runtime client-libs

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

# The substitution tool resolves tests classifiers to the main JAR.
# Point the four MiniCluster links to the matching classifier instead.
find "$share" -name 'hadoop-*-%{version}-tests.jar' | while read -r jar; do
    module=$(basename "$jar" '-%{version}-tests.jar')
    case "$module" in
        hadoop-common|hadoop-hdfs|hadoop-mapreduce-client-jobclient|hadoop-yarn-server-tests)
            fixture=%{buildroot}%{_javadir}/%{name}/$module-tests.jar
            test -f "$fixture"
            ln -srf "$fixture" "$jar"
            ;;
        *) rm -f "$jar" ;;
    esac
done
find "$share" -type l -name '*.jar' | while read -r jar; do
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
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/
%config(noreplace) %{_sysconfdir}/hadoop/
%{_bindir}/hadoop
%{_bindir}/hdfs
%{_bindir}/mapred
%{_bindir}/yarn
%{hadoop_home}/

%files client-libs -f .mfiles-client-libs
%license LICENSE-binary NOTICE-binary licenses-binary/
%endif

%changelog
%autochangelog
