# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global spark_home %{_libexecdir}/spark
# The YARN shuffle service embeds the target architecture's Netty libraries.
%global debug_package %{nil}
%global scala_binary_version 2.13
# Ammonite depends on the Scala compiler's full binary interface.
%global scala_compiler_version 2.13.18
%global jetty_version 12

Name:           spark
Version:        4.3.0
Release:        %autorelease
Summary:        Distributed data processing and analytics engine
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://spark.apache.org/
VCS:            git:https://github.com/apache/spark.git
#!RemoteAsset:  sha256:7a2444b87bc341d7c211be7cbefb63761de1839fc43165a6d3b69eb14a314ec0
Source0:        https://archive.apache.org/dist/spark/spark-%{version}/spark-%{version}.tgz
Source1:        spark-launcher.sh
BuildSystem:    maven

# Compile Spark SQL's Hive integration against Hive 4.2.
# https://github.com/apache/spark/pull/52099
# https://github.com/apache/spark/pull/56337
# https://github.com/apache/spark/pull/56390
Patch2001:      2001-spark-hive4.patch
# Use Hive 4.2 APIs in Spark SQL CLI and Thrift Server.
# https://github.com/apache/spark/pull/52099
Patch2002:      2002-spark-thriftserver-hive4.patch
# Relocate the Linux Netty libraries present in the YARN shuffle JAR.
Patch2003:      2003-spark-yarn-native.patch
# Kafka 4 removed the millisecond poll overload.
Patch2004:      2004-spark-kafka4-poll.patch
# Keep ASM frame analysis bounded for the two largest SQL matches.
Patch2005:      2005-split-spark-sql-pattern-matches.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Phive,hive-thriftserver,yarn,user-defined-protoc,spark-ganglia-lgpl,kinesis-asl,kubernetes,hadoop-cloud,jvm-profiler
BuildOption(build):  -DskipDefaultProtoc=true
BuildOption(build):  -Dspark.protoc.executable.path=%{_bindir}/protoc
BuildOption(build):  -Dconnect.plugin.executable.path=%{_bindir}/protoc-gen-grpc-java
BuildOption(build):  -DskipITs=true
BuildRequires:  diffutils
BuildRequires:  java-devel
BuildRequires:  maven-local
# Spark Connect consumes these native tools directly.
BuildRequires:  protobuf-devel
BuildRequires:  grpc-java-compiler
BuildRequires:  mvn(com.clearspring.analytics:stream)
BuildRequires:  mvn(com.esotericsoftware:kryo-shaded)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-scala_2.13)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.github.os72:protoc-jar-maven-plugin)
BuildRequires:  mvn(com.github.scopt:scopt_2.13)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.crypto.tink:tink)
BuildRequires:  mvn(com.google.guava:failureaccess)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util)
BuildRequires:  mvn(com.ibm.icu:icu4j)
# Ammonite's compiler bridge uses the full Scala version in its artifact ID.
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-cbor)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.google.cloud.bigdataoss:gcs-connector::shaded:)
BuildRequires:  mvn(com.lihaoyi:ammonite_%{scala_compiler_version})
BuildRequires:  mvn(com.ning:compress-lzf)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp)
BuildRequires:  mvn(com.squareup.okio:okio)
BuildRequires:  mvn(com.twitter:chill-java)
BuildRequires:  mvn(com.twitter:chill_2.13)
BuildRequires:  mvn(com.univocity:univocity-parsers)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(dev.ludovic.netlib:arpack)
BuildRequires:  mvn(dev.ludovic.netlib:blas)
BuildRequires:  mvn(dev.ludovic.netlib:lapack)
BuildRequires:  mvn(info.ganglia.gmetric4j:gmetric4j)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-graphite)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-jmx)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-json)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-jvm)
BuildRequires:  mvn(io.fabric8:kubernetes-client)
BuildRequires:  mvn(io.fabric8:volcano-client)
BuildRequires:  mvn(io.fabric8:volcano-model)
BuildRequires:  mvn(io.grpc:grpc-inprocess)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-services)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-api)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-impl)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-jackson)
BuildRequires:  mvn(io.netty:netty-all)
BuildRequires:  mvn(io.netty:netty-codec-http2)
BuildRequires:  mvn(io.netty:netty-handler-proxy)
BuildRequires:  mvn(io.netty:netty-tcnative-boringssl-static::linux-%{_target_cpu}:)
BuildRequires:  mvn(io.netty:netty-transport-native-epoll::linux-%{_target_cpu}:)
BuildRequires:  mvn(io.netty:netty-transport-native-unix-common)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api:4)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(me.bechberger:ap-loader-all)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(net.razorvine:pickle)
BuildRequires:  mvn(net.sf.jpam:jpam)
BuildRequires:  mvn(net.sf.py4j:py4j)
BuildRequires:  mvn(net.sourceforge.f2j:arpack_combined_all)
BuildRequires:  mvn(org.antlr:antlr4-maven-plugin)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.arrow:arrow-compression)
BuildRequires:  mvn(org.apache.arrow:arrow-memory-netty)
BuildRequires:  mvn(org.apache.arrow:arrow-vector)
BuildRequires:  mvn(org.apache.avro:avro)
BuildRequires:  mvn(org.apache.avro:avro-mapred)
BuildRequires:  mvn(org.apache.calcite.avatica:avatica-core)
BuildRequires:  mvn(org.apache.calcite:calcite-core)
BuildRequires:  mvn(org.apache.calcite:calcite-linq4j)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-crypto)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-pool2)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.curator:curator-recipes)
BuildRequires:  mvn(org.apache.datasketches:datasketches-java)
BuildRequires:  mvn(org.apache.datasketches:datasketches-memory-java17_25)
BuildRequires:  mvn(org.apache.derby:derby)
BuildRequires:  mvn(org.apache.derby:derbytools)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.hadoop:hadoop-aws)
BuildRequires:  mvn(org.apache.hadoop:hadoop-azure)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-runtime)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs)
BuildRequires:  mvn(org.apache.hadoop:hadoop-cloud-storage)
BuildRequires:  mvn(org.apache.hadoop:hadoop-huaweicloud)
BuildRequires:  mvn(org.apache.hive:hive-beeline)
BuildRequires:  mvn(org.apache.hive:hive-cli)
BuildRequires:  mvn(org.apache.hive:hive-common)
BuildRequires:  mvn(org.apache.hive:hive-exec::core:)
BuildRequires:  mvn(org.apache.hive:hive-jdbc)
BuildRequires:  mvn(org.apache.hive:hive-metastore)
BuildRequires:  mvn(org.apache.hive:hive-serde)
BuildRequires:  mvn(org.apache.hive:hive-service-rpc)
BuildRequires:  mvn(org.apache.hive:hive-shims)
BuildRequires:  mvn(org.apache.hive:hive-storage-api)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.ivy:ivy)
BuildRequires:  mvn(org.apache.kafka:kafka-clients)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-layout-template-json)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j2-impl)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-surefire-plugin)
BuildRequires:  mvn(org.apache.orc:orc-core)
BuildRequires:  mvn(org.apache.orc:orc-format)
BuildRequires:  mvn(org.apache.orc:orc-mapreduce)
BuildRequires:  mvn(org.apache.parquet:parquet-column)
BuildRequires:  mvn(org.apache.parquet:parquet-hadoop)
BuildRequires:  mvn(org.apache.thrift:libfb303)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.apache.ws.xmlschema:xmlschema-core)
BuildRequires:  mvn(org.apache.xbean:xbean-asm9-shaded)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache:apache:pom:34)
BuildRequires:  mvn(org.clapper:classutil_2.13)
BuildRequires:  mvn(org.codehaus.janino:commons-compiler)
BuildRequires:  mvn(org.codehaus.janino:janino)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils:4)
BuildRequires:  mvn(org.datanucleus:datanucleus-core)
BuildRequires:  mvn(org.eclipse.jetty.compression:jetty-compression-common)
BuildRequires:  mvn(org.eclipse.jetty.compression:jetty-compression-gzip)
BuildRequires:  mvn(org.eclipse.jetty.compression:jetty-compression-server)
BuildRequires:  mvn(org.eclipse.jetty.ee10:jetty-ee10-webapp)
BuildRequires:  mvn(org.eclipse.jetty:jetty-client:%{jetty_version})
BuildRequires:  mvn(org.eclipse.jetty:jetty-http)
BuildRequires:  mvn(org.eclipse.jetty:jetty-http:%{jetty_version})
BuildRequires:  mvn(org.eclipse.jetty:jetty-io:%{jetty_version})
BuildRequires:  mvn(org.eclipse.jetty.ee10:jetty-ee10-plus)
BuildRequires:  mvn(org.eclipse.jetty.ee10:jetty-ee10-proxy)
BuildRequires:  mvn(org.eclipse.jetty:jetty-security)
BuildRequires:  mvn(org.eclipse.jetty:jetty-security:%{jetty_version})
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server:%{jetty_version})
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet)
BuildRequires:  mvn(org.eclipse.jetty.ee10:jetty-ee10-servlet)
BuildRequires:  mvn(org.eclipse.jetty.ee10:jetty-ee10-servlets)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util:%{jetty_version})
BuildRequires:  mvn(org.fusesource.leveldbjni:leveldbjni-all)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime:4)
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet:4)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-client:4)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-common:4)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-server:4)
BuildRequires:  mvn(org.glassfish.jersey.inject:jersey-hk2:4)
BuildRequires:  mvn(org.jpmml:pmml-model)
BuildRequires:  mvn(org.json4s:json4s-jackson_2.13)
BuildRequires:  mvn(org.lz4:lz4-java)
BuildRequires:  mvn(org.objenesis:objenesis)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap)
BuildRequires:  mvn(org.rocksdb:rocksdbjni)
BuildRequires:  mvn(org.scala-lang.modules:scala-parallel-collections_2.13)
BuildRequires:  mvn(org.scala-lang.modules:scala-parser-combinators_2.13)
BuildRequires:  mvn(org.scala-lang.modules:scala-xml_2.13)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)
BuildRequires:  mvn(org.scalameta:semanticdb-shared_2.13)
BuildRequires:  mvn(org.scalanlp:breeze_2.13)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j:2)
BuildRequires:  mvn(org.slf4j:jul-to-slf4j:2)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.spark-project.spark:unused)
BuildRequires:  mvn(org.tukaani:xz)
BuildRequires:  mvn(org.wildfly.openssl:wildfly-openssl-java)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)
BuildRequires:  mvn(oro:oro)
BuildRequires:  mvn(software.amazon.awssdk:apache-client)
BuildRequires:  mvn(software.amazon.awssdk:cloudwatch)
BuildRequires:  mvn(software.amazon.awssdk:dynamodb)
BuildRequires:  mvn(software.amazon.awssdk:kinesis)
BuildRequires:  mvn(software.amazon.awssdk:netty-nio-client)
BuildRequires:  mvn(software.amazon.awssdk:s3)
BuildRequires:  mvn(software.amazon.awssdk:s3-transfer-manager)
BuildRequires:  mvn(software.amazon.awssdk:sts)
BuildRequires:  mvn(software.amazon.kinesis:amazon-kinesis-client)
BuildRequires:  mvn(software.amazon.s3.analyticsaccelerator:analyticsaccelerator-s3)
Requires:       bash
Requires:       hostname
Requires:       java-headless
Requires:       procps
# The Connect REPL links to Ammonite and the SemanticDB libraries.
Requires:       mvn(com.lihaoyi:ammonite_%{scala_compiler_version})
Requires:       mvn(org.scalameta:semanticdb-shared_2.13)
Requires:       mvn(org.apache.hadoop:hadoop-client-api)
Requires:       mvn(org.apache.hadoop:hadoop-client-runtime)
# The embedded Hive catalog uses the unshaded Hive execution library.
Requires:       mvn(org.apache.calcite:calcite-core)
Requires:       mvn(org.apache.calcite:calcite-linq4j)
Requires:       mvn(org.apache.calcite.avatica:avatica-core)
Requires:       mvn(org.apache.hadoop:hadoop-hdfs)
Requires:       mvn(org.eclipse.jetty:jetty-http)
Requires:       mvn(org.eclipse.jetty:jetty-security)
Requires:       mvn(org.eclipse.jetty:jetty-server)
Requires:       mvn(org.eclipse.jetty:jetty-servlet)
Requires:       mvn(org.eclipse.jetty:jetty-util)

%description
Apache Spark provides distributed SQL, streaming, machine learning and
general data processing. The package includes the Spark submission client,
examples, Hive SQL, YARN, Kubernetes, JVM profiling, Ganglia metrics,
Kinesis streaming and Hadoop cloud storage integrations.

%prep
%autosetup -p1 -n spark-%{version}
# The packaged Memory 7 implementation already supports Java 25. Spark's
# copy targets the older Memory API and would shadow the system class.
rm sql/catalyst/src/main/java/org/apache/datasketches/memory/internal/ResourceImpl.java

# The release archive has no Git metadata. Use the upstream release tag.
sed -i -e 's|^  echo revision=.*|  echo revision=98bc0212c94705434471627068f41e374ccab143|' \
       -e 's|^  echo branch=.*|  echo branch=v%{version}|' \
       -e 's#^  echo url=.*#  echo url=https://github.com/apache/spark.git#' \
       build/spark-build-info

# The user-defined-protoc profile uses the native tools from the build root.
# Only the default download profile needs the OS detection extension.
sed -i '/^-Dnisse.compat.osDetector$/d' .mvn/maven.config
%pom_xpath_remove "pom:profiles/pom:profile[pom:id='default-protoc']" sql/connect/common
# The new UDF worker modules do not use Spark's user-defined-protoc profile.
%pom_remove_plugin :nisse-plugin3 udf/worker/{proto,grpc}
%pom_xpath_replace "pom:plugin[pom:artifactId='protobuf-maven-plugin']/pom:configuration/pom:protocArtifact" \
    '<protocExecutable>${spark.protoc.executable.path}</protocExecutable>' udf/worker/{proto,grpc}
%pom_xpath_replace "pom:plugin[pom:artifactId='protobuf-maven-plugin']/pom:configuration/pom:pluginArtifact" \
    '<pluginExecutable>${connect.plugin.executable.path}</pluginExecutable>' udf/worker/grpc

# Hive calls OrcProto methods with com.google.protobuf types. Use the
# same system ORC classes for Spark SQL and Hive on the shared classpath.
%pom_xpath_remove "pom:dependency[pom:groupId='org.apache.orc']/pom:classifier" . sql/core
antlr4_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.antlr:antlr4-runtime)')"
%pom_xpath_set 'pom:properties/pom:antlr4.version' "$antlr4_version"
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
%pom_xpath_set 'pom:properties/pom:scala.version' "$scala_version"
ammonite_version="$(rpm -q --qf '%%{VERSION}' --whatprovides "mvn(com.lihaoyi:ammonite_$scala_version)")"
%pom_xpath_set 'pom:properties/pom:ammonite.version' "$ammonite_version"

# Keep the upstream Hadoop client assembly and its Guava and SLF4J dependencies.
# Hive and ORC also need the unrelocated Protobuf API at runtime.
%pom_add_dep com.google.protobuf:protobuf-java::runtime assembly
%pom_add_dep com.google.protobuf:protobuf-java-util::runtime assembly

# Spark and Chill use Kryo 4. Hive 4 uses the relocated kryo5 namespace.
# Exclude the additional unrelocated Kryo 5 and its ReflectASM dependency.
%pom_xpath_set "pom:dependency[pom:artifactId='hive-exec']/pom:exclusions/pom:exclusion[pom:artifactId='kryo']/pom:groupId" com.esotericsoftware

# ICU4J already contains its component modules and locale data.
%pom_xpath_inject "pom:dependency[pom:groupId='com.ibm.icu' and pom:artifactId='icu4j']" '
  <exclusions>
    <exclusion><groupId>com.ibm.icu</groupId><artifactId>*</artifactId></exclusion>
  </exclusions>'

# Keep a single SLF4J 2 provider and the JCL and Log4j 1 bridges.
# Use the Hadoop client API and runtime JARs for classes also brought
# in through Hive. The registry modules remain separate.
logging=log4j-slf4j-impl,slf4j-reload4j,reload4j,commons-logging,spring-jcl
hadoop=hadoop-annotations,hadoop-auth,hadoop-common,hadoop-hdfs-client
hadoop=$hadoop,hadoop-yarn-api,hadoop-yarn-client,hadoop-yarn-common
hadoop=$hadoop,hadoop-shaded-guava,hadoop-shaded-protobuf_3_25
%pom_xpath_inject "pom:execution[pom:id='copy-module-dependencies']/pom:configuration" \
    "<excludeArtifactIds>$logging,$hadoop,kryo,reflectasm,jsr311-api</excludeArtifactIds>"

# scopt accepts an immutable sequence. Scala 2.13 deprecates implicit array copies.
sed -i 's/parser\.parse(args, defaultParams)/parser.parse(args.toIndexedSeq, defaultParams)/' \
    examples/src/main/scala/org/apache/spark/examples/{ml,mllib}/*.scala

# The SQL shell uses jline.console directly. Hive 4 uses the JLine 3 API.
%pom_add_dep jline:jline sql/hive-thriftserver

# Keep the built-in metastore, SQL CLI and Thrift RPC on the same Hive release.
hive_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.hive:hive-common)')"
%pom_xpath_set 'pom:properties/pom:hive.version' "$hive_version"
%pom_xpath_set "pom:dependency[pom:artifactId='hive-service-rpc']/pom:version" '${hive.version}'
hive_storage_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.hive:hive-storage-api)')"
%pom_xpath_set 'pom:properties/pom:hive.storage.version' "$hive_storage_version"

hadoop_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.hadoop:hadoop-client-api)')"
%pom_xpath_set 'pom:properties/pom:hadoop.version' "$hadoop_version"
printf 'Spark %s built for Hadoop %s\n' '%{version}' "$hadoop_version" > RELEASE
%pom_xpath_set 'pom:properties/pom:slf4j.version' 2
# Spark UI and MLlib use the Jakarta interfaces. Hadoop retains javax.
%pom_xpath_set 'pom:properties/pom:jetty.version' %{jetty_version}
%pom_xpath_set 'pom:properties/pom:jersey.version' 4
# Jersey 4 ships ServletContainer and its support classes together in
# jersey-container-servlet, already a direct dependency of spark-core.
%pom_remove_dep org.glassfish.jersey.containers:jersey-container-servlet-core core
%pom_change_dep jakarta.xml.bind:jakarta.xml.bind-api ::4
%pom_change_dep org.glassfish.jaxb:jaxb-runtime ::4
protobuf_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(com.google.protobuf:protobuf-java)')"
%pom_xpath_set 'pom:properties/pom:protobuf.version' "$protobuf_version"

# In a clean RPM build scalac resolves references to Java sources first.
# Maven then compiles those sources against the generated Scala classes.
%pom_xpath_set "pom:plugin[pom:artifactId='scala-maven-plugin']/pom:configuration/pom:recompileMode" all
%pom_xpath_inject "pom:execution[pom:id='scala-compile-first']" '<phase>process-resources</phase>'
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:skipMain" false

# The plugin also translates maven.compiler.release to scalac options.
%pom_xpath_remove "pom:plugin[pom:artifactId='scala-maven-plugin']/pom:configuration/pom:args/pom:arg[.='-release' or preceding-sibling::pom:arg[1]='-release']"

# Skip upstream style and dependency checks, source archives and release SBOM.
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-enforcer-plugin . sql/hive
%pom_remove_plugin :scalastyle-maven-plugin
%pom_remove_plugin 'org.antipathy:mvn-scalafmt_${scala.binary.version}'
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :cyclonedx-maven-plugin

# The Scala plugin binds test compilation independently of Surefire.
%pom_remove_plugin -r :scalatest-maven-plugin . hadoop-cloud
# Streaming otherwise shades an empty tests archive even with test compilation disabled.
%pom_xpath_set "pom:configuration/pom:shadeTestJar" false streaming
# List profile modules explicitly for the recursive POM editor.
%pom_xpath_remove -r "pom:project/pom:dependencies/pom:dependency[pom:scope='test']" \
    . common/network-yarn resource-managers/yarn sql/hive-thriftserver
%pom_xpath_remove "//pom:execution[pom:id='scala-test-compile-first' or pom:id='generate-test-classpath']"

# Use the distribution's OpenSSL JNI binding and individual AWS SDK
# components instead of a second, shaded copy of the S3 stack.
%pom_change_dep org.wildfly.openssl:wildfly-openssl :wildfly-openssl-java hadoop-cloud
%pom_change_dep software.amazon.awssdk:bundle :s3 hadoop-cloud
%pom_add_dep software.amazon.awssdk:sts hadoop-cloud
%pom_add_dep software.amazon.awssdk:s3-transfer-manager hadoop-cloud
%pom_add_dep software.amazon.awssdk:apache-client hadoop-cloud
%pom_add_dep software.amazon.awssdk:netty-nio-client hadoop-cloud

# Install the native transports and SSL library built for this Linux architecture.
for pom in . common/network-common core; do
    %pom_xpath_remove "//pom:dependency[pom:groupId='io.netty' and (pom:classifier='linux-aarch_64' or starts-with(pom:classifier, 'osx-'))]" "$pom"
    %pom_xpath_set "//pom:dependency[pom:groupId='io.netty' and pom:classifier='linux-x86_64']/pom:classifier" "linux-%{_target_cpu}" "$pom"
done

%build -p
export JAVA_HOME=%{java_home}

%install -a
spark_root="%{buildroot}%{spark_home}"
install -d "$spark_root/jars" "$spark_root/examples/jars" "$spark_root/examples/src" \
    "%{buildroot}%{_sysconfdir}/spark" "%{buildroot}%{_bindir}"

cp -a bin sbin data "$spark_root/"
cp -a examples/src/main "$spark_root/examples/src/"
cp -a assembly/target/scala-%{scala_binary_version}/jars/. "$spark_root/jars/"
install -Dp -m 0644 common/network-yarn/target/scala-%{scala_binary_version}/spark-%{version}-yarn-shuffle.jar \
    "$spark_root/yarn/spark-%{version}-yarn-shuffle.jar"
cp -a examples/target/scala-%{scala_binary_version}/jars/. "$spark_root/examples/jars/"
cp -a conf/. "%{buildroot}%{_sysconfdir}/spark/"
ln -rs "%{buildroot}%{_sysconfdir}/spark" "$spark_root/conf"

for example_jar in "$spark_root/examples/jars/"*.jar; do
    if test -e "$spark_root/jars/${example_jar##*/}"; then
        rm "$example_jar"
    fi
done

find "$spark_root" "%{buildroot}%{_sysconfdir}/spark" -type f -name '*.cmd' -delete
# Startup scripts source these helpers and the user's copy of the template.
for config in "$spark_root"/{bin/find-spark-home,bin/load-spark-env.sh,sbin/spark-config.sh} \
    %{buildroot}%{_sysconfdir}/spark/spark-env.sh.template; do
    sed -i '1{/^#!/d;}' "$config"
    chmod 0644 "$config"
done
find "$spark_root/bin" "$spark_root/sbin" "$spark_root/examples/src/main/scripts" \
    -type f -perm /111 -exec sed -i '1s|^#!/usr/bin/env bash$|#!/bin/bash|' {} +
find "$spark_root/examples/src/main/python" -name '*.py' -exec chmod 0644 {} +
chmod 0644 "$spark_root/data/mllib/sample_linear_regression_data.txt"
# Keep both sample names when they carry the same training data.
samples="$spark_root/data/mllib"
if cmp -s "$samples/sample_libsvm_data.txt" "$samples/sample_binary_classification_data.txt"; then
    ln -f "$samples/sample_libsvm_data.txt" "$samples/sample_binary_classification_data.txt"
fi

%mvn_subst "$spark_root/jars" "$spark_root/examples/jars"
# Spark shades its own Jetty classes. The Hive metastore also loads the
# original Jetty servlet classes and Calcite through hive-exec:core.
# Warehouse calls use SnapshotException, absent from hadoop-client-api.
for artifact in org.apache.calcite:calcite-{core,linq4j} org.apache.calcite.avatica:avatica-core \
    org.apache.hadoop:hadoop-hdfs org.eclipse.jetty:jetty-{http,security,server,servlet,util}; do
    jar="$(xmvn-resolve "$artifact")"
    ln -s "$jar" "$spark_root/jars/"
done
find "$spark_root" -type l -name '*.jar' | while read -r jar; do
    target=$(readlink "$jar")
    case "$target" in
        %{_prefix}/*) ln -srf "%{buildroot}$target" "$jar" ;;
    esac
done

sed -e 's|@JAVA_HOME@|%{java_home}|g' -e 's|@SPARK_HOME@|%{spark_home}|g' \
    %{SOURCE1} > "$spark_root/openruyi-launcher"
chmod 0755 "$spark_root/openruyi-launcher"
# PySpark ships its own launchers under the upstream names in /usr/bin.
for command in spark-class spark-shell spark-sql spark-submit spark-example; do
    ln -rs "$spark_root/openruyi-launcher" "%{buildroot}%{_bindir}/apache-$command"
done
install -pm 0644 RELEASE "$spark_root/"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE licenses/
%config(noreplace) %{_sysconfdir}/spark/
%{_bindir}/apache-spark-class
%{_bindir}/apache-spark-example
%{_bindir}/apache-spark-shell
%{_bindir}/apache-spark-sql
%{_bindir}/apache-spark-submit
%{spark_home}/

%changelog
%autochangelog
