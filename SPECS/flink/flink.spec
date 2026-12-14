# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global flink_home %{_libexecdir}/flink
%global java_home %{_libdir}/jvm/java-25-openjdk

Name:           flink
Version:        2.3.1
Release:        %autorelease
Summary:        Distributed stream and batch processing engine
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://flink.apache.org/
VCS:            git:https://github.com/apache/flink.git
#!RemoteAsset:  sha256:1b0218f25ac8b0c5789cd6955140e5557201980899f977ba14b695e27edba214
Source0:        https://archive.apache.org/dist/flink/flink-%{version}/flink-%{version}-src.tgz
Source1:        flink-launcher.sh
BuildSystem:    maven
# Upstream launcher sets a Security Manager option removed by OpenJDK.
# https://openjdk.org/jeps/486
Patch0:         2000-support-current-jdks.patch
Patch1:         2001-use-user-state-for-logs.patch

# Keep the complete default Java reactor and its test artifacts. The upstream
# web profile allows this first offline build to use the Java runtime while
# the dashboard's offline Node dependencies are packaged.
BuildOption(build):  -j
BuildOption(build):  -- -Pskip-webui-build -DskipITs=true
BuildRequires:  java-25-openjdk-devel
BuildRequires:  protobuf-devel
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
BuildRequires:  mvn(com.facebook.presto:presto-hive)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.github.eirslett:frontend-maven-plugin)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.github.os72:protoc-jar-maven-plugin)
BuildRequires:  mvn(com.github.oshi:oshi-core)
BuildRequires:  mvn(com.github.tomakehurst:wiremock-jre8)
BuildRequires:  mvn(com.google.cloud.bigdataoss:gcs-connector)
BuildRequires:  mvn(com.google.cloud:google-cloud-nio)
BuildRequires:  mvn(com.google.cloud:google-cloud-storage)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(com.jayway.jsonpath:json-path)
BuildRequires:  mvn(com.knuddels:jtokkit)
BuildRequires:  mvn(com.microsoft.azure:azure)
BuildRequires:  mvn(com.openai:openai-java)
BuildRequires:  mvn(com.squareup.okhttp3:mockwebserver)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp)
BuildRequires:  mvn(com.tngtech.archunit:archunit)
BuildRequires:  mvn(com.tngtech.archunit:archunit-junit5)
BuildRequires:  mvn(com.ververica:forstjni:0.1.8)
BuildRequires:  mvn(com.ververica:frocksdbjni:8.10.0-ververica-1.0)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(io.airlift.tpch:tpch)
BuildRequires:  mvn(io.airlift:aircompressor)
BuildRequires:  mvn(io.confluent:kafka-schema-registry-client)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core:3.2.6)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-graphite:3.2.6)
BuildRequires:  mvn(io.fabric8:kubernetes-client)
BuildRequires:  mvn(io.fabric8:kubernetes-httpclient-okhttp)
BuildRequires:  mvn(io.fabric8:kubernetes-server-mock)
BuildRequires:  mvn(io.grpc:grpc-bom:pom:)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(io.opentelemetry.javaagent:opentelemetry-agent-for-testing)
BuildRequires:  mvn(io.opentelemetry.javaagent:opentelemetry-testing-common)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-logging)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-otlp)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-common)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-semconv)
BuildRequires:  mvn(io.prometheus:simpleclient)
BuildRequires:  mvn(io.prometheus:simpleclient_httpserver)
BuildRequires:  mvn(io.prometheus:simpleclient_pushgateway)
BuildRequires:  mvn(it.unimi.dsi:fastutil)
BuildRequires:  mvn(javax.activation:javax.activation-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(kr.motd.maven:os-maven-plugin)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(net.javacrumbs.json-unit:json-unit-assertj)
BuildRequires:  mvn(net.razorvine:pyrolite)
BuildRequires:  mvn(net.sf.py4j:py4j)
BuildRequires:  mvn(org.antlr:antlr4-maven-plugin)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.arrow:arrow-memory-netty)
BuildRequires:  mvn(org.apache.arrow:arrow-vector)
BuildRequires:  mvn(org.apache.avro:avro:1.11.5)
BuildRequires:  mvn(org.apache.beam:beam-runners-core-java)
BuildRequires:  mvn(org.apache.beam:beam-runners-java-fn-execution)
BuildRequires:  mvn(org.apache.calcite:calcite-core)
BuildRequires:  mvn(org.apache.calcite:calcite-testkit)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.curator:curator-test)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.flink:flink-connector-cassandra_2.12)
BuildRequires:  mvn(org.apache.flink:flink-connector-jdbc)
BuildRequires:  mvn(org.apache.flink:flink-connector-kafka)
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
BuildRequires:  mvn(org.apache.flink:flink-sql-connector-aws-kinesis-firehose)
BuildRequires:  mvn(org.apache.flink:flink-sql-connector-elasticsearch7)
BuildRequires:  mvn(org.apache.flink:flink-sql-connector-kafka)
BuildRequires:  mvn(org.apache.flink:flink-sql-connector-kinesis)
BuildRequires:  mvn(org.apache.flink:flink-sql-connector-pulsar)
BuildRequires:  mvn(org.apache.flink:flink-sql-connector-rabbitmq)
BuildRequires:  mvn(org.apache.hadoop:hadoop-aliyun)
BuildRequires:  mvn(org.apache.hadoop:hadoop-aws)
BuildRequires:  mvn(org.apache.hadoop:hadoop-azure)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.hadoop:hadoop-minicluster)
BuildRequires:  mvn(org.apache.hadoop:hadoop-minikdc)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-common)
BuildRequires:  mvn(org.apache.kafka:kafka-clients)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-layout-template-json)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j-impl)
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
BuildRequires:  mvn(org.apache.parquet:parquet-avro)
BuildRequires:  mvn(org.apache.parquet:parquet-hadoop)
BuildRequires:  mvn(org.apache.parquet:parquet-protobuf)
BuildRequires:  mvn(org.apache.pekko:pekko-actor_2.12)
BuildRequires:  mvn(org.apache.pekko:pekko-remote_2.12)
BuildRequires:  mvn(org.apache.pekko:pekko-slf4j_2.12)
BuildRequires:  mvn(org.apache:apache:pom:35)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.codehaus.jackson:jackson-mapper-asl)
BuildRequires:  mvn(org.codehaus.janino:commons-compiler)
BuildRequires:  mvn(org.codehaus.janino:janino)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.commonjava.maven.plugins:directory-maven-plugin)
BuildRequires:  mvn(org.hamcrest:hamcrest-all)
BuildRequires:  mvn(org.immutables:value)
BuildRequires:  mvn(org.immutables:value-annotations)
BuildRequires:  mvn(org.influxdb:influxdb-java)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.jcuda:jcublas)
BuildRequires:  mvn(org.jcuda:jcuda)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-terminal)
BuildRequires:  mvn(org.joda:joda-convert)
BuildRequires:  mvn(org.jsoup:jsoup)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.11.4)
BuildRequires:  mvn(org.mock-server:mockserver-netty-no-dependencies)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.mockito:mockito-subclass)
BuildRequires:  mvn(org.projectlombok:lombok)
BuildRequires:  mvn(org.quartz-scheduler:quartz)
BuildRequires:  mvn(org.reflections:reflections)
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap)
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.12)
BuildRequires:  mvn(org.scala-lang:scala-library:2.12)
BuildRequires:  mvn(org.scala-lang:scala-reflect:2.12)
BuildRequires:  mvn(org.scalatest:scalatest_2.12)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.snakeyaml:snakeyaml-engine)
BuildRequires:  mvn(org.testcontainers:junit-jupiter)
BuildRequires:  mvn(org.testcontainers:kafka)
BuildRequires:  mvn(org.testcontainers:testcontainers)
BuildRequires:  mvn(org.testcontainers:testcontainers-bom:pom:)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)
BuildRequires:  mvn(pl.project13.maven:git-commit-id-plugin)
BuildRequires:  mvn(software.amazon.awssdk:apache-client)
BuildRequires:  mvn(software.amazon.awssdk:netty-nio-client)
BuildRequires:  mvn(software.amazon.awssdk:s3)
BuildRequires:  mvn(software.amazon.awssdk:s3-transfer-manager)
BuildRequires:  mvn(software.amazon.awssdk:sts)
BuildRequires:  mvn(tools.profiler:async-profiler)
Requires:       /usr/bin/rev
Requires:       bash
Requires:       java-25-openjdk-headless

%description
Apache Flink runs stateful computations on unbounded and bounded data
streams. The package provides the local cluster and submission commands,
the SQL client, and their runtime libraries.

%prep
%autosetup -n flink-%{version} -p1
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler:2.12)')"
%pom_xpath_set 'pom:properties/pom:scala.version' "$scala_version"
# Inherit the same compiler for the Scala end-to-end example.
%pom_xpath_remove "pom:properties/pom:scala.version" flink-end-to-end-tests/flink-end-to-end-tests-scala
antlr4_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.antlr:antlr4-runtime)')"
%pom_xpath_set 'pom:properties/pom:antlr4.version' "$antlr4_version" flink-table/flink-table-code-splitter
%pom_xpath_set 'pom:properties/pom:flink.hadoop.version' 3.5.0
%pom_xpath_set 'pom:properties/pom:avro.version' 1.11.5

# Use the installed compiler for Java messages, including test fixtures.
protobuf_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(com.google.protobuf:protobuf-java)')"
%pom_xpath_set pom:properties/pom:protoc.version "$protobuf_version"
%pom_xpath_replace "pom:plugin[pom:artifactId='protoc-jar-maven-plugin']//pom:protocArtifact" \
    '<protocCommand>%{_bindir}/protoc</protocCommand>' flink-python flink-formats/flink-protobuf
%pom_xpath_replace "pom:plugin[pom:artifactId='protobuf-maven-plugin']//pom:protocArtifact" \
    '<protocExecutable>%{_bindir}/protoc</protocExecutable>' flink-formats/flink-parquet

# FLINK-40459 enables Maven 3.9 upstream. Keep the remaining checks.
%pom_xpath_set "pom:requireMavenVersion/pom:version[text()='[3.8.6]']" "[3.8.6,4)"

%build -p
export JAVA_HOME=%{java_home}

%install -a
distribution=flink-dist/target/flink-%{version}-bin/flink-%{version}
flink_root="%{buildroot}%{flink_home}"
install -d "$flink_root" "%{buildroot}%{_sysconfdir}/flink" "%{buildroot}%{_bindir}"
cp -a "$distribution/bin" "$distribution/lib" "$distribution/opt" \
    "$distribution/plugins" "$distribution/examples" "$flink_root/"
cp -a "$distribution/conf/." "%{buildroot}%{_sysconfdir}/flink/"
ln -rs "%{buildroot}%{_sysconfdir}/flink" "$flink_root/conf"
find "$flink_root" "%{buildroot}%{_sysconfdir}/flink" -type f -name '*.cmd' -delete
%mvn_subst "$flink_root/lib" "$flink_root/opt" "$flink_root/plugins" "$flink_root/examples"

sed -e 's|@JAVA_HOME@|%{java_home}|g' -e 's|@FLINK_HOME@|%{flink_home}|g' \
    -e 's|@FLINK_CONF_DIR@|%{_sysconfdir}/flink|g' \
    %{SOURCE1} > "$flink_root/openruyi-launcher"
chmod 0755 "$flink_root/openruyi-launcher"
for command in flink sql-client.sh flink-start-cluster flink-stop-cluster; do
    ln -s "%{flink_home}/openruyi-launcher" "%{buildroot}%{_bindir}/$command"
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE licenses/
%config(noreplace) %{_sysconfdir}/flink/
%{_bindir}/flink
%{_bindir}/flink-start-cluster
%{_bindir}/flink-stop-cluster
%{_bindir}/sql-client.sh
%{flink_home}/

%changelog
%autochangelog
