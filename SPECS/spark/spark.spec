# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global spark_home %{_libexecdir}/spark
%global java_home %{_libdir}/jvm/java-25-openjdk
%global hadoop_version 3.5.0
%global scala_binary_version 2.13
%global protobuf_version 33.0
%global netty_version 4.2.7.Final
%global netty_tcnative_version 2.0.74.Final

Name:           spark
Version:        4.1.4
Release:        %autorelease
Summary:        Distributed data processing and analytics engine
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://spark.apache.org/
VCS:            git:https://github.com/apache/spark.git
#!RemoteAsset:  sha256:54092b3bb507c2bb1ceec1032bec775d7f6abe024249a6227a7f8366bac46aab
Source0:        https://archive.apache.org/dist/spark/spark-%{version}/spark-%{version}.tgz
Source1:        spark-launcher.sh
BuildSystem:    maven

# Keep the upstream modules and test JARs, including the Hive SQL and YARN
# profiles. Run integration suites separately in the installed environment.
BuildOption(build):  -j
BuildOption(build):  -- -Phive,hive-thriftserver,yarn,hadoop-provided,user-defined-protoc -DskipDefaultProtoc=true -Dspark.protoc.executable.path=%{_libexecdir}/protobuf33/protoc -Dconnect.plugin.executable.path=%{_bindir}/protoc-gen-grpc-java -DskipITs=true
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
# Spark Connect consumes these native tools directly.
BuildRequires:  protobuf33-compiler = %{protobuf_version}
BuildRequires:  /usr/bin/protoc-gen-grpc-java
BuildRequires:  mvn(com.clearspring.analytics:stream)
BuildRequires:  mvn(com.databricks:databricks-jdbc)
BuildRequires:  mvn(com.esotericsoftware:kryo-shaded)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-scala_2.13)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.github.jnr:jnr-posix)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.github.os72:protoc-jar-maven-plugin)
BuildRequires:  mvn(com.github.sbt.junit:jupiter-interface)
BuildRequires:  mvn(com.github.scopt:scopt_2.13)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.crypto.tink:tink)
BuildRequires:  mvn(com.google.guava:failureaccess)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:4.%{protobuf_version})
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util:4.%{protobuf_version})
BuildRequires:  mvn(com.h2database:h2)
BuildRequires:  mvn(com.ibm.db2:jcc)
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(com.lihaoyi:ammonite_2.13.17)
BuildRequires:  mvn(com.microsoft.sqlserver:mssql-jdbc)
BuildRequires:  mvn(com.ning:compress-lzf)
BuildRequires:  mvn(com.oracle.database.jdbc:ojdbc17)
BuildRequires:  mvn(com.teradata.jdbc:terajdbc)
BuildRequires:  mvn(com.twitter:chill-java)
BuildRequires:  mvn(com.twitter:chill_2.13)
BuildRequires:  mvn(com.typesafe:mima-core_2.13)
BuildRequires:  mvn(com.univocity:univocity-parsers)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(dev.ludovic.netlib:arpack)
BuildRequires:  mvn(dev.ludovic.netlib:blas)
BuildRequires:  mvn(dev.ludovic.netlib:lapack)
BuildRequires:  mvn(eu.maveniverse.maven.nisse:extension:0.4.6)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core) = 4.2.37
BuildRequires:  mvn(io.dropwizard.metrics:metrics-graphite) = 4.2.37
BuildRequires:  mvn(io.dropwizard.metrics:metrics-jmx) = 4.2.37
BuildRequires:  mvn(io.dropwizard.metrics:metrics-json) = 4.2.37
BuildRequires:  mvn(io.dropwizard.metrics:metrics-jvm) = 4.2.37
BuildRequires:  mvn(io.grpc:grpc-inprocess)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-services)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-api)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-impl)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-jackson)
BuildRequires:  mvn(io.netty:netty-all:%{netty_version})
BuildRequires:  mvn(io.netty:netty-codec-http2:%{netty_version})
BuildRequires:  mvn(io.netty:netty-handler-proxy:%{netty_version})
BuildRequires:  mvn(io.netty:netty-tcnative-boringssl-static::linux-%{_arch}:%{netty_tcnative_version})
BuildRequires:  mvn(io.netty:netty-transport-native-epoll::linux-%{_arch}:%{netty_version})
BuildRequires:  mvn(io.netty:netty-transport-native-unix-common:%{netty_version})
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires:  mvn(net.razorvine:pickle)
BuildRequires:  mvn(net.sf.jpam:jpam)
BuildRequires:  mvn(net.sf.py4j:py4j)
BuildRequires:  mvn(net.snowflake:snowflake-jdbc)
BuildRequires:  mvn(net.sourceforge.f2j:arpack_combined_all)
BuildRequires:  mvn(org.antlr:antlr4-maven-plugin)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.arrow:arrow-compression)
BuildRequires:  mvn(org.apache.arrow:arrow-memory-netty)
BuildRequires:  mvn(org.apache.arrow:arrow-vector)
BuildRequires:  mvn(org.apache.avro:avro)
BuildRequires:  mvn(org.apache.avro:avro-mapred)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-crypto)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-pool2)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.curator:curator-recipes)
BuildRequires:  mvn(org.apache.curator:curator-test)
BuildRequires:  mvn(org.apache.datasketches:datasketches-java)
BuildRequires:  mvn(org.apache.derby:derby)
BuildRequires:  mvn(org.apache.derby:derbytools)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.hadoop:hadoop-aws)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-api) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-minicluster)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-runtime) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-minikdc)
BuildRequires:  mvn(org.apache.hive:hive-beeline:2.3.10)
BuildRequires:  mvn(org.apache.hive:hive-cli:2.3.10)
BuildRequires:  mvn(org.apache.hive:hive-common:2.3.10)
BuildRequires:  mvn(org.apache.hive:hive-exec::core:) = 2.3.10
BuildRequires:  mvn(org.apache.hive:hive-jdbc:2.3.10)
BuildRequires:  mvn(org.apache.hive:hive-llap-client:2.3.10)
BuildRequires:  mvn(org.apache.hive:hive-llap-common:2.3.10)
BuildRequires:  mvn(org.apache.hive:hive-metastore:2.3.10)
BuildRequires:  mvn(org.apache.hive:hive-serde:2.3.10)
BuildRequires:  mvn(org.apache.hive:hive-service-rpc:2.3.10)
BuildRequires:  mvn(org.apache.hive:hive-shims:2.3.10)
BuildRequires:  mvn(org.apache.hive:hive-storage-api)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.httpcomponents:httpmime)
BuildRequires:  mvn(org.apache.ivy:ivy)
BuildRequires:  mvn(org.apache.kafka:kafka-clients)
BuildRequires:  mvn(org.apache.kafka:kafka_2.13)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-layout-template-json) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j2-impl) = 2.24.3
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-surefire-plugin)
BuildRequires:  mvn(org.apache.orc:orc-core::shaded-protobuf:)
BuildRequires:  mvn(org.apache.orc:orc-format::shaded-protobuf:)
BuildRequires:  mvn(org.apache.orc:orc-mapreduce::shaded-protobuf:)
BuildRequires:  mvn(org.apache.parquet:parquet-avro)
BuildRequires:  mvn(org.apache.parquet:parquet-column)
BuildRequires:  mvn(org.apache.parquet:parquet-column::tests:)
BuildRequires:  mvn(org.apache.parquet:parquet-common::tests:)
BuildRequires:  mvn(org.apache.parquet:parquet-encoding::tests:)
BuildRequires:  mvn(org.apache.parquet:parquet-hadoop)
BuildRequires:  mvn(org.apache.parquet:parquet-hadoop::tests:)
BuildRequires:  mvn(org.apache.thrift:libfb303)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.apache.ws.xmlschema:xmlschema-core)
BuildRequires:  mvn(org.apache.xbean:xbean-asm9-shaded)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache:apache:pom:34)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.clapper:classutil_2.13)
BuildRequires:  mvn(org.codehaus.janino:commons-compiler)
BuildRequires:  mvn(org.codehaus.janino:janino)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.datanucleus:datanucleus-core)
BuildRequires:  mvn(org.eclipse.jetty:jetty-client) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-http) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-plus) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-proxy) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-security) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-server) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlets) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-util) = 11.0.26
BuildRequires:  mvn(org.fusesource.leveldbjni:leveldbjni-all)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet)
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet-core)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-client)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-common)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-server)
BuildRequires:  mvn(org.glassfish.jersey.inject:jersey-hk2)
BuildRequires:  mvn(org.glassfish.jersey.test-framework.providers:jersey-test-framework-provider-simple)
BuildRequires:  mvn(org.jmock:jmock-junit5)
BuildRequires:  mvn(org.jpmml:pmml-model)
BuildRequires:  mvn(org.json4s:json4s-jackson_2.13)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter) = 6.0.0
BuildRequires:  mvn(org.junit:junit-bom:pom:6.0.0)
BuildRequires:  mvn(org.lz4:lz4-java)
BuildRequires:  mvn(org.mariadb.jdbc:mariadb-java-client)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.objenesis:objenesis)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.postgresql:postgresql)
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap)
BuildRequires:  mvn(org.rocksdb:rocksdbjni)
BuildRequires:  mvn(org.scala-lang.modules:scala-parallel-collections_2.13)
BuildRequires:  mvn(org.scala-lang.modules:scala-parser-combinators_2.13)
BuildRequires:  mvn(org.scala-lang.modules:scala-xml_2.13)
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.13.18)
BuildRequires:  mvn(org.scala-lang:scala-library:2.13.18)
BuildRequires:  mvn(org.scala-lang:scala-reflect:2.13.18)
BuildRequires:  mvn(org.scalacheck:scalacheck_2.13)
BuildRequires:  mvn(org.scalameta:semanticdb-shared_2.13)
BuildRequires:  mvn(org.scalanlp:breeze_2.13)
BuildRequires:  mvn(org.scalatest:scalatest-maven-plugin)
BuildRequires:  mvn(org.scalatest:scalatest_2.13)
BuildRequires:  mvn(org.scalatestplus:mockito-5-12_2.13)
BuildRequires:  mvn(org.scalatestplus:scalacheck-1-18_2.13)
BuildRequires:  mvn(org.scalatestplus:selenium-4-21_2.13)
BuildRequires:  mvn(org.seleniumhq.selenium:htmlunit3-driver)
BuildRequires:  mvn(org.seleniumhq.selenium:selenium-java)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j)
BuildRequires:  mvn(org.slf4j:jul-to-slf4j) = 2.0.17
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
BuildRequires:  mvn(org.tukaani:xz)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)
BuildRequires:  mvn(oro:oro)
Requires:       bash
Requires:       java-25-openjdk-headless
Requires:       mvn(org.apache.hadoop:hadoop-client-api) = %{hadoop_version}
Requires:       mvn(org.apache.hadoop:hadoop-client-runtime) = %{hadoop_version}

%description
Apache Spark provides distributed SQL, streaming, machine learning and
general data processing. The package includes the Spark submission client,
the example programs, and the Hive SQL and YARN integrations.

%prep
%autosetup -n spark-%{version}
%pom_xpath_set 'pom:properties/pom:antlr4.version' 4.13.2
%pom_xpath_set 'pom:properties/pom:scala.version' 2.13.18
%pom_xpath_set 'pom:properties/pom:hadoop.version' %{hadoop_version}
%pom_xpath_set 'pom:properties/pom:protobuf.version' 4.%{protobuf_version}
%pom_xpath_set 'pom:properties/pom:netty.version' %{netty_version}
%pom_xpath_set 'pom:properties/pom:netty-tcnative.version' %{netty_tcnative_version}

# Maven can resolve the ordinary Hadoop client packages directly.
%pom_remove_dep -r org.spark-project.spark:unused

# Install the native transports and SSL library built for this Linux architecture.
for pom in . common/network-common core; do
    %pom_xpath_remove "//pom:dependency[pom:groupId='io.netty' and (pom:classifier='linux-aarch_64' or starts-with(pom:classifier, 'osx-'))]" "$pom"
    %pom_xpath_set "//pom:dependency[pom:groupId='io.netty' and pom:classifier='linux-x86_64']/pom:classifier" "linux-%{_arch}" "$pom"
done

%build -p
export JAVA_HOME=%{java_home}
test "$(%{_libexecdir}/protobuf33/protoc --version)" = "libprotoc %{protobuf_version}"

%install -a
spark_root="%{buildroot}%{spark_home}"
install -d "$spark_root/jars" "$spark_root/examples/jars" "$spark_root/examples/src" \
    "%{buildroot}%{_sysconfdir}/spark" "%{buildroot}%{_bindir}"

cp -a bin sbin data "$spark_root/"
cp -a examples/src/main "$spark_root/examples/src/"
cp -a assembly/target/scala-%{scala_binary_version}/jars/. "$spark_root/jars/"
cp -a examples/target/scala-%{scala_binary_version}/jars/. "$spark_root/examples/jars/"
cp -a conf/. "%{buildroot}%{_sysconfdir}/spark/"
ln -rs "%{buildroot}%{_sysconfdir}/spark" "$spark_root/conf"

# The launcher starts with SPARK_HOME/jars before it composes the submission
# classpath. Link the provided Hadoop client JARs there for both steps.
for component in hadoop-client-api hadoop-client-runtime; do
    client_jar=$(xmvn-resolve "org.apache.hadoop:$component")
    test -f "$client_jar"
    if ! rpm -qf --qf '%%{VERSION}\n' "$client_jar" | grep -Fx "%{hadoop_version}"; then
        exit 1
    fi
    find "$spark_root/jars" -maxdepth 1 -name "$component-*.jar" -delete
    ln -s "$client_jar" "$spark_root/jars/$component.jar"
done

for example_jar in "$spark_root/examples/jars/"*.jar; do
    if test -e "$spark_root/jars/${example_jar##*/}"; then
        rm "$example_jar"
    fi
done

find "$spark_root" "%{buildroot}%{_sysconfdir}/spark" -type f -name '*.cmd' -delete
%mvn_subst "$spark_root/jars" "$spark_root/examples/jars"

sed -e 's|@JAVA_HOME@|%{java_home}|g' -e 's|@SPARK_HOME@|%{spark_home}|g' \
    %{SOURCE1} > "$spark_root/openruyi-launcher"
chmod 0755 "$spark_root/openruyi-launcher"
for command in spark-class spark-shell spark-sql spark-submit spark-example; do
    ln -s "%{spark_home}/openruyi-launcher" "%{buildroot}%{_bindir}/$command"
done
printf 'Spark %s built for Hadoop %s\n' '%{version}' '%{hadoop_version}' > "$spark_root/RELEASE"

%check
export SPARK_HOME="%{buildroot}%{spark_home}"
export SPARK_CONF_DIR="%{buildroot}%{_sysconfdir}/spark"
export SPARK_LOCAL_IP=127.0.0.1

"$SPARK_HOME/bin/spark-submit" --version > spark-version.log 2>&1 || { cat spark-version.log; exit 1; }
grep -F 'version %{version}' spark-version.log
"$SPARK_HOME/bin/run-example" --master 'local[2]' SparkPi 2 > spark-pi.log 2>&1 || { cat spark-pi.log; exit 1; }
grep -F 'Pi is roughly ' spark-pi.log
"$SPARK_HOME/bin/spark-sql" --master 'local[2]' \
    --conf spark.sql.catalogImplementation=in-memory \
    -e 'SELECT 21 + 21' > spark-sql.log 2>&1 || { cat spark-sql.log; exit 1; }
grep -Fx '42' spark-sql.log

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE licenses/
%config(noreplace) %{_sysconfdir}/spark/
%{_bindir}/spark-class
%{_bindir}/spark-example
%{_bindir}/spark-shell
%{_bindir}/spark-sql
%{_bindir}/spark-submit
%{spark_home}/

%changelog
%autochangelog
