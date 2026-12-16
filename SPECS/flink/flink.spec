# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# These integrations have additional SDK, driver or native library requirements.
%bcond cloud 0
%bcond python 0
%bcond kubernetes 0
%bcond native_backends 0
%bcond external_services 0
%bcond examples 0

# Shaded JNI libraries are architecture specific and already stripped.
%global debug_package %{nil}
%global flink_home %{_libexecdir}/flink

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

# Build the distribution with the upstream offline web profile.
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Pskip-webui-build
BuildOption(build):  -DskipITs=true
BuildOption(build):  -DrecompileMode=all

BuildRequires:  fmpp
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(at.yawk.lz4:lz4-java)
BuildRequires:  mvn(com.esotericsoftware:kryo)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.github.oshi:oshi-core)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(com.jayway.jsonpath:json-path)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(io.airlift:aircompressor)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-graphite)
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
BuildRequires:  mvn(org.antlr:antlr4-maven-plugin)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.avro:avro)
BuildRequires:  mvn(org.apache.calcite:calcite-core)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.flink:flink-shaded-asm-9)
BuildRequires:  mvn(org.apache.flink:flink-shaded-force-shading)
BuildRequires:  mvn(org.apache.flink:flink-shaded-guava)
BuildRequires:  mvn(org.apache.flink:flink-shaded-jackson)
BuildRequires:  mvn(org.apache.flink:flink-shaded-jsonpath)
BuildRequires:  mvn(org.apache.flink:flink-shaded-netty)
BuildRequires:  mvn(org.apache.flink:flink-shaded-netty-tcnative-dynamic)
BuildRequires:  mvn(org.apache.flink:flink-shaded-swagger)
BuildRequires:  mvn(org.apache.flink:flink-shaded-zookeeper-3)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-common)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-layout-template-json)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j-impl)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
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
BuildRequires:  mvn(org.apache:apache:pom:35)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.codehaus.janino:commons-compiler)
BuildRequires:  mvn(org.codehaus.janino:janino)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.immutables:value)
BuildRequires:  mvn(org.immutables:value-annotations)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-terminal)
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
BuildRequires:  mvn(tools.profiler:async-profiler)

%if %{with cloud}
BuildRequires:  mvn(com.aliyun.oss:aliyun-sdk-oss)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-core)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-dynamodb)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-kms)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-s3)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-sts)
BuildRequires:  mvn(com.facebook.presto.hadoop:hadoop-apache2)
BuildRequires:  mvn(com.facebook.presto:presto-hive)
BuildRequires:  mvn(com.google.cloud.bigdataoss:gcs-connector)
BuildRequires:  mvn(com.google.cloud:google-cloud-storage)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(io.grpc:grpc-bom:pom:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-aliyun)
BuildRequires:  mvn(org.apache.hadoop:hadoop-aws)
BuildRequires:  mvn(org.apache.hadoop:hadoop-azure)
BuildRequires:  mvn(software.amazon.awssdk:apache-client)
BuildRequires:  mvn(software.amazon.awssdk:netty-nio-client)
BuildRequires:  mvn(software.amazon.awssdk:s3)
BuildRequires:  mvn(software.amazon.awssdk:s3-transfer-manager)
BuildRequires:  mvn(software.amazon.awssdk:sts)
%endif
%if %{with python}
BuildRequires:  mvn(org.apache.arrow:arrow-memory-netty)
BuildRequires:  mvn(org.apache.arrow:arrow-vector)
BuildRequires:  protobuf-devel
BuildRequires:  mvn(com.alibaba:pemja)
BuildRequires:  mvn(com.github.os72:protoc-jar-maven-plugin)
BuildRequires:  mvn(net.razorvine:pyrolite)
BuildRequires:  mvn(net.sf.py4j:py4j)
BuildRequires:  mvn(org.apache.beam:beam-runners-core-java)
BuildRequires:  mvn(org.apache.beam:beam-runners-java-fn-execution)
%endif
%if %{with kubernetes}
BuildRequires:  mvn(io.fabric8:kubernetes-client)
BuildRequires:  mvn(io.fabric8:kubernetes-httpclient-okhttp)
%endif
%if %{with native_backends}
BuildRequires:  mvn(com.ververica:forstjni)
BuildRequires:  mvn(com.ververica:frocksdbjni)
%endif
%if %{with external_services}
BuildRequires:  mvn(com.knuddels:jtokkit)
BuildRequires:  mvn(com.openai:openai-java)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp)
BuildRequires:  mvn(io.confluent:kafka-schema-registry-client)
BuildRequires:  mvn(org.influxdb:influxdb-java)
%endif
%if %{with examples}
BuildRequires:  mvn(org.apache.flink:flink-connector-kafka)
BuildRequires:  mvn(org.apache.maven.archetype:archetype-packaging)
BuildRequires:  mvn(org.apache.maven.plugins:maven-archetype-plugin)
BuildRequires:  mvn(org.jcuda:jcublas)
BuildRequires:  mvn(org.jcuda:jcuda)
%endif

Requires:       bash
Requires:       hostname
Requires:       java-headless
Requires:       mvn(org.apache.hadoop:hadoop-client-api)
Requires:       mvn(org.apache.hadoop:hadoop-client-runtime)

%patchlist
# Upstream launcher sets a Security Manager option removed by OpenJDK.
# https://openjdk.org/jeps/486
2000-support-current-jdks.patch
# Default to a user-writable location for Flink logs.
2001-use-user-state-for-logs.patch
# Use the Zstandard stream from the system JNI provider.
2002-use-system-zstd-stream.patch
# Route Flink ORC output through ORC's physical writer.
2003-use-orc-physical-writer.patch

%description
Apache Flink runs stateful computations on unbounded and bounded data
streams. The package provides the local cluster and submission commands,
the SQL client, YARN support and runtime libraries for local and Hadoop
file systems. The default build omits the web dashboard, cloud storage
connectors, Kubernetes, Python, native state backends, optional external
services and examples.

%prep
%autosetup -n flink-%{version} -p1
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler:2.12)')"
%pom_xpath_set 'pom:properties/pom:scala.version' "$scala_version"
antlr4_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.antlr:antlr4-runtime)')"
%pom_xpath_set 'pom:properties/pom:antlr4.version' "$antlr4_version" flink-table/flink-table-code-splitter
hadoop_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.hadoop:hadoop-common)')"
%pom_xpath_set 'pom:properties/pom:flink.hadoop.version' "$hadoop_version"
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

# Match parquet-protobuf when resolving the descriptor of a generated message.
sed -i -e 's/import com.twitter.elephantbird.util.Protobufs;/import com.google.protobuf.Internal;/' \
    -e 's/Protobufs.getMessageDescriptor(protoMessage)/Internal.getDefaultInstance(protoMessage).getDescriptorForType()/' \
    flink-formats/flink-parquet/src/main/java/org/apache/flink/formats/parquet/protobuf/PatchedProtoWriteSupport.java

# Only tests and the documentation generator consume the test classifiers.
for module in flink-architecture-tests flink-tests flink-end-to-end-tests \
    flink-test-utils-parent flink-yarn-tests flink-fs-tests flink-docs tools/ci/flink-ci-tools; do
    %pom_disable_module "$module"
done
%pom_xpath_remove "//pom:module[text()='flink-tests-java17']"
%pom_disable_module flink-connector-datagen-test flink-connectors
%pom_disable_module flink-table-test-utils flink-table
%pom_remove_dep -r org.apache.flink:flink-test-utils-junit
%pom_xpath_remove -r "pom:dependencies/pom:dependency[pom:scope='test']"
%pom_remove_dep org.testcontainers:testcontainers-bom
# Only PojoTypeExtractionTest and InitOutputPathTest use Lombok.
%pom_xpath_remove "pom:annotationProcessorPaths[pom:path/pom:artifactId='lombok']" flink-core
%pom_remove_dep org.junit:junit-bom

# These supplemental programs are consumed only by the Web, Avro and
# client test suites. Their jar goals otherwise run with no test classes.
%pom_xpath_remove "pom:execution[pom:phase='process-test-classes']" \
    flink-runtime-web flink-formats/flink-avro flink-clients

# The format modules and state API generate schemas only for their tests.
%pom_remove_plugin :avro-maven-plugin flink-formats/flink-{avro,parquet} flink-libraries/flink-state-processing-api
%pom_remove_plugin :protobuf-maven-plugin flink-formats/flink-parquet
%pom_remove_plugin :protoc-jar-maven-plugin flink-formats/flink-protobuf
%pom_xpath_remove -f "pom:dependency[pom:scope='test']" flink-formats/flink-sql-*

# Keep the reactor, the dist dependencies and the assembly descriptors in sync.
assembly=flink-dist/src/main/assemblies
%if %{without cloud}
for fs in flink-s3-fs-{base,hadoop,presto,native} flink-{oss,azure,gs}-fs-hadoop; do
    %pom_disable_module "$fs" flink-filesystems
    if [ "$fs" != flink-s3-fs-base ]; then
        %pom_remove_dep ":$fs" flink-dist
    fi
done
%pom_xpath_remove "//*[local-name()='file'][contains(.,'flink-filesystems/flink-s3-') or contains(.,'flink-oss-fs') or contains(.,'flink-azure-fs') or contains(.,'flink-gs-fs')]" "$assembly/opt.xml"
%endif
%if %{with python}
protobuf_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(com.google.protobuf:protobuf-java)')"
%pom_xpath_set pom:properties/pom:protoc.version "$protobuf_version"
%pom_xpath_replace "pom:plugin[pom:artifactId='protoc-jar-maven-plugin']//pom:protocArtifact" \
    '<protocCommand>%{_bindir}/protoc</protocCommand>' flink-python
%else
%pom_disable_module flink-python
%pom_remove_dep :flink-python flink-dist
%pom_xpath_remove "//*[local-name()='file' or local-name()='fileSet'][contains(.,'flink-python')]" \
    "$assembly/bin.xml" "$assembly/opt.xml"
%endif
%if %{without kubernetes}
%pom_disable_module flink-kubernetes
%pom_remove_dep :flink-kubernetes flink-dist
%pom_xpath_remove "//*[local-name()='fileSet'][contains(.,'kubernetes-bin')]" "$assembly/bin.xml"
%endif
%if %{without native_backends}
# Both native backends require Flink-specific extensions to the upstream JNI.
for backend in flink-statebackend-{rocksdb,forst}; do
    %pom_disable_module "$backend" flink-state-backends
    %pom_remove_dep ":$backend" flink-dist
%if %{with examples}
    # StateMachineExample selects the backend by configuration name.
    %pom_remove_dep ":$backend" flink-examples/flink-examples-streaming
%endif
done
%endif
%if %{without external_services}
%pom_disable_module flink-models
%pom_disable_module flink-avro-confluent-registry flink-formats
%pom_xpath_remove "pom:module[.='flink-sql-avro-confluent-registry']" flink-formats
for metric in flink-metrics-{influxdb,datadog}; do
    %pom_disable_module "$metric" flink-metrics
    %pom_remove_dep ":$metric" flink-dist
done
%pom_xpath_remove "//*[local-name()='file'][contains(.,'flink-metrics-influxdb') or contains(.,'flink-metrics-datadog')]" "$assembly/plugins.xml"
%endif
%if %{without examples}
for module in flink-examples flink-walkthroughs flink-quickstart; do
    %pom_disable_module "$module"
done
%pom_xpath_remove "pom:dependency[starts-with(pom:artifactId,'flink-examples-')]" flink-dist
%pom_xpath_remove "//*[local-name()='fileSet'][contains(.,'flink-examples/')]" "$assembly/bin.xml"
%endif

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
%pom_remove_plugin :directory-maven-plugin
%pom_xpath_inject pom:project/pom:properties '<rootDir>${maven.multiModuleProjectDirectory}</rootDir>'
# The skip-webui-build profile still requires the frontend plugin to load.
%pom_remove_plugin :frontend-maven-plugin flink-runtime-web
# FLINK-37078 applied to older Hadoop releases using Jackson 1.
%pom_remove_dep org.codehaus.jackson:jackson-mapper-asl . flink-filesystems/flink-hadoop-fs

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
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:executions" flink-dist

# FLINK-40459 enables Maven 3.9 upstream. Keep the remaining checks.
%pom_xpath_set "pom:requireMavenVersion/pom:version[text()='[3.8.6]']" "[3.8.6,4)"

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
flink_root="%{buildroot}%{flink_home}"
install -d "$flink_root" "%{buildroot}%{_sysconfdir}/flink" "%{buildroot}%{_bindir}"
cp -a "$distribution/bin" "$distribution/lib" "$distribution/opt" \
    "$distribution/plugins" "$flink_root/"
if [ -d "$distribution/examples" ]; then
    cp -a "$distribution/examples" "$flink_root/"
fi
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

%mvn_subst "$flink_root/lib" "$flink_root/opt" "$flink_root/plugins"
if [ -d "$flink_root/examples" ]; then
    %mvn_subst "$flink_root/examples"
fi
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
%config(noreplace) %{_sysconfdir}/flink/
%{_bindir}/flink
%{_bindir}/flink-start-cluster
%{_bindir}/flink-stop-cluster
%{_bindir}/sql-client.sh
%{flink_home}/

%changelog
%autochangelog
