# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global calcite_version 1.42.0
%global kafka_connector_version 5.1.0
# Shaded JNI libraries are architecture specific and already stripped.
%global debug_package %{nil}
%global flink_home %{_libexecdir}/flink

Name:           flink
Version:        2.4.0
Release:        %autorelease
Summary:        Distributed stream and batch processing engine
License:        Apache-2.0 AND BSD-3-Clause AND 0BSD AND ISC AND MIT
URL:            https://flink.apache.org/
VCS:            git:https://github.com/apache/flink.git
#!RemoteAsset:  sha256:ca8c42a19284e10e85f2cc1db793fee776843a9b2ef3fe82ff85a5abf0abf42f
Source0:        https://archive.apache.org/dist/flink/flink-%{version}/flink-%{version}-src.tgz
Source1:        flink-launcher.sh
# Build the connector against the reactor's Flink API and the system Kafka client.
#!RemoteAsset:  sha256:baca4c59e456fc77eeea301c19e32f373c8c169f343856b3e2ca79aefc7203c6
Source2:        https://codeload.github.com/apache/flink-connector-kafka/tar.gz/refs/tags/v%{kafka_connector_version}#/flink-connector-kafka-%{kafka_connector_version}.tar.gz
# Rebase Flink's private planner overrides on the matching Calcite sources.
#!RemoteAsset:  sha256:51f1f4332ab7be1684ca7fdf1062406d18480ffdd18ac48b494043b27205aea2
Source3:        https://codeload.github.com/apache/calcite/tar.gz/refs/tags/calcite-%{calcite_version}#/calcite-calcite-%{calcite_version}.tar.gz
# Locked npm tarballs for Linux x86_64 and riscv64. The vendor build.sh
# selects the production graph from this release's package-lock.json.
#!RemoteAsset:  sha256:5c62a63aff65890ba899405b1b5f16d7ea4d99de3b381f5b7013cc0b3dd8cdaa
Source4:        https://github.com/DingliZhang/flink-dashboard-npm-vendor/releases/download/v%{version}/flink-dashboard-npm-vendor-%{version}.tar
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipITs=true
BuildOption(build):  -DrecompileMode=all

BuildRequires:  coreutils
BuildRequires:  fmpp
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(at.yawk.lz4:lz4-java)
BuildRequires:  mvn(com.alibaba:pemja)
BuildRequires:  mvn(com.aliyun.oss:aliyun-sdk-oss)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-core)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-dynamodb)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-kms)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-s3)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-sts)
BuildRequires:  mvn(com.esotericsoftware:kryo)
BuildRequires:  mvn(com.facebook.presto.hadoop:hadoop-apache2)
BuildRequires:  mvn(com.facebook.presto:presto-hive::s3:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.github.oshi:oshi-core)
BuildRequires:  mvn(com.google.cloud.bigdataoss:gcs-connector)
BuildRequires:  mvn(com.google.cloud:google-cloud-storage)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(com.jayway.jsonpath:json-path)
BuildRequires:  mvn(com.knuddels:jtokkit)
BuildRequires:  mvn(com.openai:openai-java) >= 5
BuildRequires:  mvn(com.squareup.okhttp3:okhttp)
BuildRequires:  mvn(com.twitter.elephantbird:elephant-bird-core)
BuildRequires:  mvn(com.ververica:forstjni)
BuildRequires:  mvn(com.ververica:frocksdbjni)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(io.airlift:aircompressor)
BuildRequires:  mvn(io.confluent:kafka-schema-registry-client)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-graphite)
BuildRequires:  mvn(io.fabric8:kubernetes-client)
BuildRequires:  mvn(io.fabric8:kubernetes-httpclient-okhttp)
BuildRequires:  mvn(io.grpc:grpc-bom:pom:)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(io.opentelemetry.semconv:opentelemetry-semconv)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-logging)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-otlp)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-common)
BuildRequires:  mvn(io.prometheus:simpleclient)
BuildRequires:  mvn(io.prometheus:simpleclient_httpserver)
BuildRequires:  mvn(io.prometheus:simpleclient_pushgateway)
BuildRequires:  mvn(it.unimi.dsi:fastutil)
BuildRequires:  mvn(javax.activation:javax.activation-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(kr.motd.maven:os-maven-plugin)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(net.razorvine:pickle)
BuildRequires:  mvn(net.razorvine:pyrolite)
BuildRequires:  mvn(net.sf.py4j:py4j)
BuildRequires:  mvn(org.antlr:antlr4-maven-plugin)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.arrow:arrow-memory-netty)
BuildRequires:  mvn(org.apache.arrow:arrow-vector)
BuildRequires:  mvn(org.apache.avro:avro)
BuildRequires:  mvn(org.apache.beam:beam-runners-core-java)
BuildRequires:  mvn(org.apache.beam:beam-runners-java-fn-execution) >= 2.75
# SQL conformance and the ASOF join grammar require the newer Calcite API.
BuildRequires:  mvn(org.apache.calcite:calcite-core) >= %{calcite_version}
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.flink:flink-connector-parent:pom:)
BuildRequires:  mvn(org.apache.flink:flink-shaded-asm-9)
BuildRequires:  mvn(org.apache.flink:flink-shaded-force-shading)
BuildRequires:  mvn(org.apache.flink:flink-shaded-guava)
BuildRequires:  mvn(org.apache.flink:flink-shaded-jackson)
BuildRequires:  mvn(org.apache.flink:flink-shaded-jackson-module-jsonSchema)
BuildRequires:  mvn(org.apache.flink:flink-shaded-jsonpath)
BuildRequires:  mvn(org.apache.flink:flink-shaded-netty)
BuildRequires:  mvn(org.apache.flink:flink-shaded-netty-tcnative-dynamic)
BuildRequires:  mvn(org.apache.flink:flink-shaded-swagger)
BuildRequires:  mvn(org.apache.flink:flink-shaded-zookeeper-3)
BuildRequires:  mvn(org.apache.hadoop:hadoop-aliyun)
BuildRequires:  mvn(org.apache.hadoop:hadoop-aws)
BuildRequires:  mvn(org.apache.hadoop:hadoop-azure)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-common)
BuildRequires:  mvn(org.apache.kafka:kafka-clients)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-layout-template-json)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j2-impl)
BuildRequires:  mvn(org.apache.maven.archetype:archetype-packaging)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-archetype-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-surefire-plugin)
BuildRequires:  mvn(org.apache.orc:orc-core)
BuildRequires:  mvn(org.apache.orc:orc-core::nohive:)
BuildRequires:  mvn(org.apache.orc:orc-format::shaded-protobuf:)
BuildRequires:  mvn(org.apache.parquet:parquet-avro)
BuildRequires:  mvn(org.apache.parquet:parquet-hadoop)
BuildRequires:  mvn(org.apache.parquet:parquet-protobuf)
BuildRequires:  mvn(org.apache.pekko:pekko-actor_2.12)
BuildRequires:  mvn(org.apache.pekko:pekko-remote_2.12)
BuildRequires:  mvn(org.apache.pekko:pekko-slf4j_2.12)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache:apache:pom:35)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.codehaus.jackson:jackson-mapper-asl)
BuildRequires:  mvn(org.codehaus.janino:commons-compiler)
BuildRequires:  mvn(org.codehaus.janino:janino)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.immutables:value)
BuildRequires:  mvn(org.immutables:value-annotations)
BuildRequires:  mvn(org.influxdb:influxdb-java)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.jcuda:jcublas)
BuildRequires:  mvn(org.jcuda:jcuda)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-terminal)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.11.4)
BuildRequires:  mvn(org.openjdk.jol:jol-core)
BuildRequires:  mvn(org.quartz-scheduler:quartz)
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap)
BuildRequires:  mvn(org.scala-lang.modules:scala-asm)
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.12)
BuildRequires:  mvn(org.scala-lang:scala-library:2.12)
BuildRequires:  mvn(org.scala-lang:scala-reflect:2.12)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.snakeyaml:snakeyaml-engine)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
BuildRequires:  mvn(software.amazon.awssdk:apache-client)
BuildRequires:  mvn(software.amazon.awssdk:aws-crt-client)
BuildRequires:  mvn(software.amazon.awssdk:netty-nio-client)
BuildRequires:  mvn(software.amazon.awssdk:s3)
BuildRequires:  mvn(software.amazon.awssdk:s3-transfer-manager)
BuildRequires:  mvn(software.amazon.awssdk:sts)
BuildRequires:  mvn(tools.jackson.core:jackson-databind)
BuildRequires:  mvn(tools.profiler:async-profiler)
BuildRequires:  nodejs
BuildRequires:  npm
BuildRequires:  protobuf-devel
BuildRequires:  tar

Requires:       bash
Requires:       hostname
Requires:       java-headless
Requires:       mvn(org.apache.hadoop:hadoop-client-api)
Requires:       mvn(org.apache.hadoop:hadoop-client-runtime)
Requires:       mvn(org.openjdk.jol:jol-core)

%patchlist
# Calcite 1.42 delegates numeric limits to the DECIMAL type rules.
2000-flink-calcite-decimal.patch
# Preserve FLINK-39945 and the UUID value changes from CALCITE-7716.
2001-rebase-planner-overrides-on-calcite-1.42.patch
# Keep the planner loader compatible with Calcite subquery rules.
2002-align-subquery-rules-with-calcite-1.42.patch
# Swagger 3 exposes the Jackson 3 mapper API.
2005-use-jackson3-for-swagger-models.patch
# OpenAI Java 5 returns Optional for model data and error headers.
2006-adapt-model-responses-to-openai-java-5.patch
# Default to a user-writable location for Flink logs.
2001-use-user-state-for-logs.patch
# Use the Zstandard stream from the system JNI provider.
2002-use-system-zstd-stream.patch
# Route Flink ORC output through ORC's physical writer.
2003-use-orc-physical-writer.patch
# Translate the SDK v1 writer contract to Hadoop 3.5 S3A calls.
2004-use-hadoop-s3a-write-api.patch

%description
Apache Flink runs stateful computations on bounded and unbounded data
streams. The distribution includes the local cluster, YARN, Kubernetes,
SQL and Python support, cloud file systems, native state backends,
metrics reporters, model integrations, the REST API, the monitoring
dashboard and examples.

%prep
%autosetup -n flink-%{version} -N -a 2
# Rebase the planner overrides used by the system Calcite builtins and rules.
tar -xf %{SOURCE3} --strip-components=4 \
    -C flink-table/flink-table-planner/src/main \
    calcite-calcite-%{calcite_version}/core/src/main/java/org/apache/calcite/{util/BuiltInMethod,runtime/SqlFunctions,rex/RexBuilder,rex/RexLiteral,rel/rules/SubQueryRemoveRule}.java
%autopatch -p1
# Scala 2.12 reads these Java signatures before javac. It cannot parse
# explicit receivers or nullness annotations on arrays and qualified types.
calcite=flink-table/flink-table-planner/src/main/java/org/apache/calcite
sed -i '/@UnknownInitialization RexLiteral this,/d; s/@UnknownInitialization RexLiteral this)/)/' "$calcite/rex/RexLiteral.java"
sed -i -E 's/ @(Nullable|PolyNull) \[\]/[]/g; s/\.@PolyNull /./g' "$calcite/runtime/SqlFunctions.java"
# Flink examples use KafkaSource and the connector uses Flink's runtime.
# Build both in the same reactor to avoid a dependency on an older Flink.
kafka=flink-connector-kafka-%{kafka_connector_version}
# Keep the two Apache notices distinct in the license directory.
cp -p "$kafka/LICENSE" LICENSE-kafka
cp -p "$kafka/NOTICE" NOTICE-kafka
%pom_xpath_inject /pom:project/pom:modules "<module>$kafka</module>"
%pom_xpath_set pom:properties/pom:flink.version %{version} "$kafka"
# Kafka 4.4 requires an explicit wait limit, just as in commitTransaction.
sed -i 's/result.await();/result.await((long) getField("maxBlockTimeMs"), java.util.concurrent.TimeUnit.MILLISECONDS, "flushing new partitions");/' \
    "$kafka"/flink-connector-kafka/src/main/java/org/apache/flink/connector/kafka/sink/internal/FlinkKafkaInternalProducer.java
# The connector and Flink share the same JUnit BOM in this reactor.
%pom_xpath_set pom:properties/pom:junit5.version 5.11.4 "$kafka"
%pom_xpath_set "pom:dependency[pom:artifactId='flink-connector-kafka']/pom:version" \
    %{kafka_connector_version} flink-examples/flink-examples-streaming
%pom_xpath_set pom:properties/pom:jcuda.version \
    "$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.jcuda:jcuda)')" \
    flink-examples/flink-examples-streaming
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler:2.12)')"
%pom_xpath_set 'pom:properties/pom:scala.version' "$scala_version"
antlr4_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.antlr:antlr4-runtime)')"
%pom_xpath_set 'pom:properties/pom:antlr4.version' "$antlr4_version" flink-table/flink-table-code-splitter
# Keep the relocated ZooKeeper client in sync with flink-shaded.
zk_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.zookeeper:zookeeper)')"
%pom_xpath_set 'pom:properties/pom:zookeeper.version' "$zk_version"
hadoop_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.hadoop:hadoop-common)')"
%pom_xpath_set 'pom:properties/pom:flink.hadoop.version' "$hadoop_version"
%pom_xpath_set 'pom:properties/pom:fs.hadoopshaded.version' "$hadoop_version" flink-filesystems
# This plugin embeds the Presto filesystem independently of the query engine.
presto=flink-filesystems/flink-s3-fs-presto
# The distribution Presto adapter uses hadoop-auth. Keep its Reload4j
# bindings out of this plugin, as in Flink's other Hadoop dependencies.
%pom_xpath_inject "pom:dependency[pom:artifactId='hadoop-apache2']" '
  <exclusions>
    <exclusion><groupId>ch.qos.reload4j</groupId><artifactId>reload4j</artifactId></exclusion>
    <exclusion><groupId>org.slf4j</groupId><artifactId>slf4j-reload4j</artifactId></exclusion>
  </exclusions>' "$presto"
%pom_xpath_inject "pom:dependency[pom:artifactId='presto-hive']" '<classifier>s3</classifier>' "$presto"
# Flink's placeholder has instanceSize()I. Airlift uses JOL's actual
# instanceSize()J. Load the system JOL without bundling it in the plugin.
rm "$presto"/src/main/java/org/openjdk/jol/info/{ClassLayout,package-info}.java
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:configuration/pom:archive/pom:manifestEntries" \
    "<Class-Path>file:$(xmvn-resolve org.openjdk.jol:jol-core)</Class-Path>" "$presto"
%pom_xpath_set 'pom:properties/pom:avro.version' any
%pom_xpath_set 'pom:properties/pom:dropwizard.version' any flink-metrics

# Flink's Java version check needs only the last component of 1.8 or 17+.
sed -i 's/ | rev | cut -d "\." -f 1 | rev/ | cut -d "." -f 2/' \
    flink-dist/src/main/flink-bin/bin/config.sh

# Both variants now let ORC serialize its own stripe and footer metadata.
rm flink-formats/flink-orc/src/main/java/org/apache/flink/orc/writer/PhysicalWriterImpl.java
rm flink-formats/flink-orc-nohive/src/main/java/org/apache/flink/orc/nohive/writer/NoHivePhysicalWriterImpl.java

# The one-argument overload returns null when the option is absent.
sed -i 's/getOptionValue(addressOption.getOpt(), null)/getOptionValue(addressOption.getOpt())/' \
    flink-yarn/src/main/java/org/apache/flink/yarn/cli/AbstractYarnCli.java

# ORC's nohive reader uses the relocated Protobuf classes in orc-format.
%pom_xpath_set 'pom:properties/pom:orc.version' any
%pom_xpath_inject "pom:dependency[pom:artifactId='orc-core']/pom:exclusions" \
    '<exclusion><groupId>org.apache.orc</groupId><artifactId>orc-format</artifactId></exclusion>' \
    flink-formats/flink-orc-nohive
%pom_add_dep org.apache.orc:orc-format flink-formats/flink-orc-nohive \
    '<classifier>shaded-protobuf</classifier>'

# Hadoop 3.5 exposes the key provider API under Azure Blob File System.
sed -i -e 's/fs\.azure\.KeyProviderException/fs.azurebfs.contracts.exceptions.KeyProviderException/g' \
    -e 's/fs\.azure\.KeyProvider/fs.azurebfs.services.KeyProvider/g' \
    flink-filesystems/flink-azure-fs-hadoop/src/main/java/org/apache/flink/fs/azurefs/EnvironmentVariableKeyProvider.java

# These modules are dedicated to unit and integration tests.
for module in flink-architecture-tests flink-tests flink-end-to-end-tests \
    flink-test-utils-parent flink-yarn-tests flink-fs-tests; do
    %pom_disable_module "$module"
done
%pom_xpath_remove "//pom:module[text()='flink-tests-java17']"
%pom_disable_module flink-connector-datagen-test flink-connectors
%pom_disable_module flink-table-test-utils flink-table
%pom_disable_module flink-connector-kafka-e2e-tests "$kafka"
%pom_remove_dep -r org.apache.flink:flink-test-utils-junit
%pom_xpath_remove -r "pom:dependencies/pom:dependency[pom:scope='test']"
%pom_remove_dep org.testcontainers:testcontainers-bom . "$kafka"
# Only PojoTypeExtractionTest and InitOutputPathTest use Lombok.
%pom_xpath_remove "pom:annotationProcessorPaths[pom:path/pom:artifactId='lombok']" flink-core
# Documentation uses endpoint helpers from the skipped test JARs.
# Compile the original helpers as part of the documentation generator.
docs=flink-docs/src/main/java/org/apache/flink
for helper in \
    flink-runtime/src/test/java/org/apache/flink/runtime/blob/NoOpTransientBlobService.java \
    flink-runtime/src/test/java/org/apache/flink/runtime/rest/util/NoOp{ExecutionGraphCache,FatalErrorHandler}.java \
    flink-runtime/src/test/java/org/apache/flink/runtime/rest/util/Documenting*Endpoint.java \
    flink-table/flink-sql-gateway/src/test/java/org/apache/flink/table/gateway/rest/util/DocumentingSqlGatewayRestEndpoint.java; do
    install -Dpm 0644 "$helper" "$docs/${helper#*/org/apache/flink/}"
done
%pom_xpath_remove "pom:dependency[pom:type='test-jar']" flink-docs
%pom_add_dep tools.jackson.core:jackson-databind flink-docs

# These supplemental programs are consumed only by the Web, Avro and
# client test suites. Their jar goals otherwise run with no test classes.
%pom_xpath_remove "pom:execution[pom:phase='process-test-classes']" \
    flink-runtime-web flink-formats/flink-avro flink-clients

# The format modules and state API generate schemas only for their tests.
%pom_remove_plugin :avro-maven-plugin flink-formats/flink-{avro,parquet} flink-libraries/flink-state-processing-api
%pom_remove_plugin :protobuf-maven-plugin flink-formats/flink-{parquet,protobuf}
%pom_xpath_remove -f "pom:dependency[pom:scope='test']" flink-formats/flink-sql-*

# Use the distribution compiler for the Python bridge's Protobuf messages.
protobuf_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(com.google.protobuf:protobuf-java)')"
%pom_xpath_set pom:properties/pom:protoc.version "$protobuf_version"
# Pyrolite 5 split its pickle implementation into a separate artifact.
%pom_add_dep net.razorvine:pickle flink-python
%pom_remove_plugin io.github.ascopes:protobuf-maven-plugin flink-python
protoc -I flink-python/pyflink/proto --java_out=flink-python/src/main/java \
    flink-python/pyflink/proto/flink-fn-execution.proto

# These package-phase executions only stage the Python integration tests.
%pom_xpath_remove "pom:execution[pom:id='build-test-jars']" flink-python
%pom_xpath_remove "pom:execution[pom:configuration/pom:outputDirectory[contains(.,'test-dependencies')]]" \
    flink-python "$kafka/flink-python"
# Both dependency plugin blocks staged only the test archives.
%pom_remove_plugin :maven-dependency-plugin flink-python "$kafka/flink-python"
%pom_remove_plugin :maven-source-plugin "$kafka/flink-connector-kafka"
%pom_remove_plugin :exec-maven-plugin "$kafka"
# CI downloads Python lint and test scripts from GitHub in the validate phase.
%pom_remove_plugin :wagon-maven-plugin "$kafka/flink-python"

# The RPM uses the distribution directory directly. Skip the build-tree
# symlink, source reporting and upstream release checks.
%pom_xpath_remove "pom:profile[pom:id='symlink-build-target']" flink-dist
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin -r :maven-checkstyle-plugin
%pom_remove_plugin -r :spotless-maven-plugin
%pom_remove_plugin -r :japicmp-maven-plugin
%pom_remove_plugin -r :cyclonedx-maven-plugin

# Source releases have no Git checkout. Let EnvironmentInformation
# use its upstream defaults and keep the filtered project version.
%pom_remove_plugin :git-commit-id-plugin flink-runtime
sed -i '/^git\./d' flink-runtime/src/main/resources-filtered/.flink-runtime.version.properties
%pom_remove_plugin :directory-maven-plugin . "$kafka"
%pom_xpath_inject pom:project/pom:properties '<rootDir>${maven.multiModuleProjectDirectory}</rootDir>'
# Use the distribution Node.js and npm instead of downloading toolchains.
%pom_remove_plugin :frontend-maven-plugin flink-runtime-web

# Service attributes moved into the stable semantic conventions artifact.
otel=flink-metrics/flink-metrics-otel
%pom_change_dep io.opentelemetry:opentelemetry-semconv io.opentelemetry.semconv:opentelemetry-semconv:any "$otel"
%pom_xpath_inject "pom:artifactSet/pom:includes[pom:include='io.opentelemetry:*']" \
    '<include>io.opentelemetry.semconv:opentelemetry-semconv</include>' "$otel"
sed -i -e 's/semconv.resource.attributes.ResourceAttributes/semconv.ServiceAttributes/' \
    -e 's/ResourceAttributes\./ServiceAttributes./g' \
    "$otel/src/main/java/org/apache/flink/metrics/otel/OpenTelemetryReporterBase.java"

# The public SDK exposes collectAllMetrics through CollectionRegistration.
sed -i -e 's/sdk.metrics.internal.export.MetricProducer/sdk.metrics.export.CollectionRegistration/' \
    -e 's/MetricReporter, MetricProducer, Scheduled/MetricReporter, CollectionRegistration, Scheduled/' \
    "$otel/src/main/java/org/apache/flink/metrics/otel/OpenTelemetryMetricReporter.java"

# The standard jar lifecycle already creates the main artifact before shading.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:executions" \
    flink-dist flink-filesystems/flink-s3-fs-presto flink-filesystems/flink-s3-fs-hadoop

# Accept the distribution Maven 3.x with the upstream minimum version.
%pom_xpath_set "pom:requireMavenVersion/pom:version[text()='[3.9.16]']" "[3.9.16,4)"

# Commons Compress in the bootstrap toolchain omits Zstandard support.
%pom_add_dep com.github.luben:zstd-jni:any flink-core

# Flink ships its own complete Calcite grammar and templates. Generate
# them in the build step with the distribution FMPP and JavaCC.
sql=flink-table/flink-sql-parser
%pom_remove_plugin :maven-dependency-plugin "$sql"
%pom_remove_plugin :maven-resources-plugin "$sql"
%pom_remove_plugin :drill-fmpp-maven-plugin "$sql"
%pom_remove_plugin :javacc-maven-plugin "$sql"

# Keep scala-compile-first for the mixed Java/Scala planner.
%pom_xpath_remove -r "pom:execution[pom:id='scala-test-compile']" flink-table
%pom_remove_plugin :maven-source-plugin flink-table/flink-table-planner

# Use the public API of the target platform for the table examples.
# Keep the deprecation check without inheriting the internal JDK exports.
%pom_xpath_inject "pom:execution[pom:id='compile']/pom:configuration" \
    '<release>${target.java.version}</release><compilerArgs combine.self="override"/>' flink-examples/flink-examples-table

# OkHttp 3 accepts the media type before the request body.
sed -i -E 's/RequestBody.create\((compressedData|requestBody), JSON_MEDIA_TYPE\)/RequestBody.create(JSON_MEDIA_TYPE, \1)/' \
    flink-models/flink-model-triton/src/main/java/org/apache/flink/model/triton/TritonInferenceModelFunction.java

# The system Scala compiler keeps its ASM backend in a separate artifact.
%pom_xpath_inject "pom:artifactSet/pom:includes[pom:include='org.scala-lang:*']" \
    '<include>org.scala-lang.modules:scala-asm</include>' \
    flink-table/flink-table-planner-loader-bundle

# The isolated planner can see Janino classes from flink-table-runtime,
# but ServiceLoader also needs the provider entry inside the planner.
planner=flink-table/flink-table-planner-loader-bundle/src/main/resources
provider=META-INF/services/org.codehaus.commons.compiler.ICompilerFactory
mkdir -p "$planner"
(cd "$planner" && jar xf "$(xmvn-resolve org.codehaus.janino:janino)" "$provider")
test -s "$planner/$provider"

%build -p
# Flink's Maven resources include web/** from the Angular output directory.
tar -xf %{SOURCE4}
(
    export npm_config_cache="$PWD/npm-cache"
    export npm_config_offline=true
    export npm_config_update_notifier=false
    export NG_CLI_ANALYTICS=false
    export NG_BUILD_MAX_WORKERS=4
    cd flink-runtime-web/web-dashboard
    cp "$npm_config_cache"/package{,-lock}.json .
    npm ci --offline --ignore-scripts --no-audit --no-fund
    npm run build
    test -s web/index.html
    test -s web/3rdpartylicenses.txt
)

export JAVA_HOME=%{java_home}
sql=flink-table/flink-sql-parser
codegen=$PWD/$sql/src/main/codegen
fmpp -C "$codegen/config.fmpp" -S "$codegen/templates" -O "$sql/target/generated-parser"
parser="$sql/src/main/java/org/apache/flink/sql/parser/impl"
mkdir -p "$parser"
java -cp "$(xmvn-resolve net.java.dev.javacc:javacc)" javacc -STATIC=false -LOOKAHEAD:1 \
    -OUTPUT_DIRECTORY:"$parser" "$sql/target/generated-parser/javacc/Parser.jj"

# JavaCC guards returns to keep subsequent switch breaks reachable. Use the
# constant condition from the Calcite package for javac's assignment checks.
sed -i '/SqlNode PatternFactor() /,/^  }$/s/if ("" != null)/if (true)/g' \
    "$parser/FlinkSqlParserImpl.java"

%install -a
distribution=flink-dist/target/flink-%{version}-bin/flink-%{version}
jar tf "$distribution/lib/flink-dist-%{version}.jar" > flink-dist.files
grep -Fx web/index.html flink-dist.files
grep -Fx web/3rdpartylicenses.txt flink-dist.files
flink_root="%{buildroot}%{flink_home}"
install -d "$flink_root" "%{buildroot}%{_sysconfdir}/flink" "%{buildroot}%{_bindir}"
cp -a "$distribution/bin" "$distribution/lib" "$distribution/opt" \
    "$distribution/plugins" "$distribution/examples" "$flink_root/"
cp -a "$distribution/conf/." "%{buildroot}%{_sysconfdir}/flink/"
ln -rs "%{buildroot}%{_sysconfdir}/flink" "$flink_root/conf"
find "$flink_root" "%{buildroot}%{_sysconfdir}/flink" -type f -name '*.cmd' -delete
chmod 0644 "$flink_root/plugins/README.txt"
# The shell launchers and the GPU discovery command source these helpers.
for config in "$flink_root"/bin/{bash-java-utils.sh,config.sh} \
    "$flink_root/plugins/external-resource-gpu/gpu-discovery-common.sh"; do
    sed -i '1{/^#!/d;}' "$config"
    chmod 0644 "$config"
done
find "$flink_root/bin" "$flink_root/plugins" -type f -perm /111 -name '*.sh' \
    -exec sed -i '1s|^#!/usr/bin/env bash$|#!/bin/bash|' {} +
sed -i '1s|^#!/usr/bin/env bash$|#!/bin/bash|' "$flink_root/bin/flink"

%mvn_subst "$flink_root/lib" "$flink_root/opt" "$flink_root/plugins" "$flink_root/examples"
# XMvn adds Maven coordinates to the manifests of local artifacts. Link
# the distribution names to those JARs as well as the external libraries.
for jar in "$flink_root"/{lib,opt}/flink-*-%{version}.jar \
           "$flink_root"/plugins/*/flink-*-%{version}.jar; do
    module=$(basename "$jar" -%{version}.jar)
    case "$module" in
        flink-dist) module='flink-dist_*' ;;
        flink-scala_*) module=flink-dist-${module#flink-} ;;
    esac
    target=$(find %{buildroot}%{_prefix} -type f -path "*/java/%{name}/$module.jar" -print -quit)
    test -f "$target"
    ln -srf "$target" "$jar"
done
find "$flink_root" -type l -name '*.jar' | while read -r jar; do
    target=$(readlink "$jar")
    case "$target" in
        %{_prefix}/*) ln -srf "%{buildroot}$target" "$jar" ;;
    esac
done

sed -e 's|@JAVA_HOME@|%{java_home}|g' -e 's|@FLINK_HOME@|%{flink_home}|g' \
    -e 's|@FLINK_CONF_DIR@|%{_sysconfdir}/flink|g' \
    -e 's|@HADOOP_CLIENT_CP@|%{_javadir}/hadoop/hadoop-client-api.jar:%{_javadir}/hadoop/hadoop-client-runtime.jar|g' \
    %{SOURCE1} > "$flink_root/openruyi-launcher"
chmod 0755 "$flink_root/openruyi-launcher"
for command in flink sql-client.sh flink-start-cluster flink-stop-cluster; do
    ln -rs "$flink_root/openruyi-launcher" "%{buildroot}%{_bindir}/$command"
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE licenses/
%license LICENSE-kafka NOTICE-kafka
%license flink-runtime-web/web-dashboard/web/3rdpartylicenses.txt
%config(noreplace) %{_sysconfdir}/flink/
%{_bindir}/flink
%{_bindir}/flink-start-cluster
%{_bindir}/flink-stop-cluster
%{_bindir}/sql-client.sh
%{flink_home}/

%changelog
%autochangelog
