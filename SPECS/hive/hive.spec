# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hive_home    %{_libexecdir}/hive
%global java_home    %{_libdir}/jvm/java-25-openjdk

Name:           hive
Version:        4.2.1
Release:        %autorelease
Summary:        SQL data warehouse for distributed storage
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://hive.apache.org/
VCS:            git:https://github.com/apache/hive.git
#!RemoteAsset:  sha256:cdf0bf8e8c9ac056d18d6bd30e90610ce5b46d94a1a82f95061e1bb6e3434471
Source0:        https://archive.apache.org/dist/hive/hive-%{version}/apache-hive-%{version}-src.tar.gz
Patch2000:      2000-remove-quality-and-generation-plugins.patch
Patch2001:      2001-adapt-antrun-and-web-template-generation.patch
Patch2002:      2002-skip-remote-resources.patch
Patch2003:      2003-use-current-antlr-versions.patch
Patch2004:      2004-add-hplsql-generated-source-root.patch
Patch2005:      2005-add-llap-protobuf-source-root.patch
Patch2006:      2006-adapt-jjwt-012-api.patch
Patch2007:      2007-trim-datasketches-hive-adapters.patch
Patch2008:      2008-remove-atlas-replication-integration.patch
Patch2009:      2009-remove-ranger-rest-implementation.patch
Patch2010:      2010-trim-heavy-optional-integrations.patch
Patch2011:      2011-replace-pac4j-bearer-extraction.patch
Patch2012:      2012-trim-zookeeper-backed-llap-security.patch
Patch2013:      2013-trim-saml-jsp-and-pam-integrations.patch
Patch2014:      2014-add-beeline-terminal-fallback.patch
Patch2015:      2015-trim-replication-groovy-cache-and-llap-output.patch
Patch2016:      2016-adapt-generated-thrift-bindings-part1.patch
Patch2017:      2017-adapt-generated-thrift-bindings-part2.patch
Patch2018:      2018-adapt-generated-thrift-bindings-part3.patch
Patch2019:      2019-update-thrift-process-function-signatures.patch
Patch2020:      2020-add-thrift-uuid-protocol-methods.patch
Patch2021:      2021-add-jetbrains-annotations-dependency.patch
Patch2022:      2022-add-metrics-jmx-dependency.patch
Patch2023:      2023-adapt-metrics4-jmx-import.patch
Patch2024:      2024-adapt-metastore-dependency-versions.patch
Patch2025:      2025-trim-optional-otel-and-pam-integrations.patch
Patch2026:      2026-remove-mockito-production-reflection-helper.patch
Patch2027:      2027-replace-spring-ldap-filter-encoding.patch
Patch2028:      2028-remove-llap-servlet-registration.patch
Patch2029:      2029-trim-runtime-and-test-dependencies.patch
Patch2030:      2030-disable-mini-cluster-shims.patch
Patch2031:      2031-trim-packaging-assembly.patch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  protobuf25-compiler
BuildRequires:  hadoop
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.apache.tez:tez-api)
BuildRequires:  mvn(org.apache.tez:tez-runtime-library)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(net.sf.supercsv:super-csv)
BuildRequires:  mvn(com.github.edwgiz:maven-shade-plugin.log4j2-cachefile-transformer)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache.curator:curator-client)
BuildRequires:  mvn(org.apache.curator:curator-framework)
BuildRequires:  mvn(org.apache.curator:curator-recipes)
BuildRequires:  mvn(org.apache.avro:avro:1.11.4)
BuildRequires:  mvn(org.apache.orc:orc-core)
BuildRequires:  mvn(org.apache.thrift:libfb303)
BuildRequires:  mvn(org.apache.derby:derby)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(org.antlr:ST4)
BuildRequires:  mvn(org.antlr:antlr)
BuildRequires:  mvn(org.antlr:antlr-runtime)
BuildRequires:  mvn(org.antlr:antlr4)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.commons:commons-jexl3)
BuildRequires:  mvn(com.github.joshelser:dropwizard-metrics-hadoop-metrics2-reporter)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-jmx)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-jvm)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-json)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j2-impl) = 2.24.3
BuildRequires:  mvn(com.tdunning:json)
BuildRequires:  mvn(com.opencsv:opencsv)
BuildRequires:  mvn(com.esri.geometry:esri-geometry-api)
BuildRequires:  mvn(org.apache.parquet:parquet-hadoop)
BuildRequires:  mvn(com.esotericsoftware:kryo)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(org.jodd:jodd-util)
BuildRequires:  mvn(org.reflections:reflections)
BuildRequires:  mvn(org.apache.calcite:calcite-core)
BuildRequires:  mvn(org.apache.calcite:calcite-linq4j)
BuildRequires:  mvn(org.apache.calcite:calcite-druid)
BuildRequires:  mvn(org.apache.orc:orc-tools)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-api)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-impl)
BuildRequires:  mvn(io.jsonwebtoken:jjwt-jackson)
BuildRequires:  mvn(org.apache.datasketches:datasketches-java)
BuildRequires:  mvn(org.apache.datasketches:datasketches-memory)
BuildRequires:  mvn(org.datanucleus:datanucleus-maven-plugin)
BuildRequires:  mvn(org.datanucleus:datanucleus-core)
BuildRequires:  mvn(org.datanucleus:datanucleus-api-jdo)
BuildRequires:  mvn(org.datanucleus:datanucleus-rdbms)
BuildRequires:  mvn(org.datanucleus:javax.jdo)
BuildRequires:  mvn(com.zaxxer:HikariCP)
BuildRequires:  mvn(com.cronutils:cron-utils)
BuildRequires:  mvn(sqlline:sqlline)
BuildRequires:  mvn(org.springframework:spring-core)
BuildRequires:  mvn(org.springframework:spring-beans)
BuildRequires:  mvn(org.springframework:spring-tx)
BuildRequires:  mvn(org.springframework:spring-jdbc)
BuildRequires:  mvn(com.nimbusds:oauth2-oidc-sdk)
BuildRequires:  mvn(org.jline:jline)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(org.eclipse.jetty:jetty-http) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-rewrite) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-server) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-webapp) = 9.4.58.v20250814

Requires:       hadoop
Requires:       java-25-openjdk-headless

%description
Apache Hive provides SQL access to data stored in distributed systems.
It includes the metastore, HiveServer2, and the Beeline command line client.

%prep
%autosetup -n apache-hive-%{version}-src -N
%patch -P 2000 -p1
%patch -P 2001 -p1
%patch -P 2002 -p1
install -d llap-common/src/gen/protobuf
install -d standalone-metastore/metastore-common/target/generated-sources
%{_libexecdir}/protobuf25/protoc \
    -Istandalone-metastore/metastore-common/src/main/protobuf/org/apache/hadoop/hive/metastore \
    --java_out=standalone-metastore/metastore-common/target/generated-sources \
    standalone-metastore/metastore-common/src/main/protobuf/org/apache/hadoop/hive/metastore/*.proto
%{_libexecdir}/protobuf25/protoc -Illap-common/src/protobuf --java_out=llap-common/src/gen/protobuf llap-common/src/protobuf/*.proto
install -d ql/target/generated-sources/java
%{_libexecdir}/protobuf25/protoc -Iql/src/protobuf/java --java_out=ql/target/generated-sources/java ql/src/protobuf/java/*.proto
%patch -P 2003 -p1
%patch -P 2004 -p1
install -d parser/target/generated-sources/java
antlr_cp="$(xmvn-resolve org.antlr:antlr):$(xmvn-resolve org.antlr:antlr-runtime):$(xmvn-resolve org.antlr:ST4)"
java -cp "$antlr_cp" org.antlr.Tool -fo parser/target/generated-sources/java \
    parser/src/java/org/apache/hadoop/hive/ql/parse/HiveLexer.g \
    parser/src/java/org/apache/hadoop/hive/ql/parse/HiveLexerStandard.g \
    parser/src/java/org/apache/hadoop/hive/ql/parse/HiveParser.g \
    parser/src/java/org/apache/hadoop/hive/ql/parse/HintParser.g
test -f parser/target/generated-sources/java/HiveParser.java
install -d standalone-metastore/metastore-server/build/generated-sources
antlr4_cp="$(xmvn-resolve org.antlr:antlr4):$(xmvn-resolve org.antlr:antlr4-runtime):$(xmvn-resolve org.antlr:antlr-runtime):$(xmvn-resolve org.antlr:ST4):$(xmvn-resolve org.abego.treelayout:org.abego.treelayout.core):$(xmvn-resolve com.ibm.icu:icu4j)"
java -cp "$antlr4_cp" org.antlr.v4.Tool -visitor \
    -package org.apache.hadoop.hive.metastore.parser \
    -o standalone-metastore/metastore-server/build/generated-sources \
    standalone-metastore/metastore-server/src/main/java/org/apache/hadoop/hive/metastore/parser/PartitionFilter.g4
find standalone-metastore/metastore-server/build/generated-sources -name PartitionFilterParser.java | grep -q .
install -d hplsql/target/generated-sources/antlr4
java -cp "$antlr4_cp" org.antlr.v4.Tool -visitor \
    -package org.apache.hive.hplsql \
    -o hplsql/target/generated-sources/antlr4 \
    hplsql/src/main/antlr4/org/apache/hive/hplsql/Hplsql.g4
find hplsql/target/generated-sources/antlr4 -name HplsqlParser.java | grep -q .
%patch -P 2005 -p1
%pom_disable_module accumulo-handler
%pom_disable_module contrib
%pom_disable_module druid-handler
%pom_disable_module hbase-handler
%pom_disable_module jdbc-handler
%pom_disable_module hcatalog
%pom_disable_module streaming
%pom_disable_module llap-ext-client
%pom_disable_module llap-server
%pom_disable_module kudu-handler
%pom_disable_module testutils
%pom_disable_module kafka-handler
%pom_disable_module iceberg
%pom_remove_dep org.apache.hive:hive-testutils packaging/pom.xml
%pom_remove_dep org.apache.hive:hive-contrib packaging/pom.xml
%pom_remove_dep org.apache.hive:hive-hbase-handler packaging/pom.xml
%pom_remove_dep org.apache.hive:hive-druid-handler packaging/pom.xml
%pom_remove_dep org.apache.hive:hive-iceberg-handler packaging/pom.xml
%pom_remove_dep org.apache.hive:kafka-handler packaging/pom.xml
%pom_remove_dep org.apache.hive:hive-jdbc-handler packaging/pom.xml
%pom_remove_dep org.apache.hive:hive-accumulo-handler packaging/pom.xml
%pom_remove_dep org.apache.hive:hive-llap-ext-client packaging/pom.xml
%pom_remove_dep org.apache.hive:hive-llap-server packaging/pom.xml
%pom_remove_dep org.apache.hive:hive-streaming packaging/pom.xml
%pom_remove_dep org.apache.hive.hcatalog:hive-hcatalog-core packaging/pom.xml
%pom_remove_dep org.apache.hive.hcatalog:hive-hcatalog-pig-adapter packaging/pom.xml
%pom_remove_dep org.apache.hive.hcatalog:hive-hcatalog-server-extensions packaging/pom.xml
%pom_remove_dep org.apache.hive.hcatalog:hive-webhcat packaging/pom.xml
%pom_remove_dep org.apache.hive.hcatalog:hive-webhcat-java-client packaging/pom.xml
%pom_remove_dep org.apache.hive:hive-standalone-metastore-rest-catalog packaging/pom.xml
%pom_remove_dep org.apache.hive:hive-kudu-handler packaging/pom.xml
%pom_remove_plugin org.codehaus.mojo:license-maven-plugin packaging/pom.xml
sed -i 's|<avro.version>1.12.0</avro.version>|<avro.version>1.11.4</avro.version>|' pom.xml
sed -i 's|<curator.version>5.7.1</curator.version>|<curator.version>5.4.0</curator.version>|' pom.xml
sed -i 's|<jjwt.version>0.10.5</jjwt.version>|<jjwt.version>0.12.6</jjwt.version>|' pom.xml
sed -i 's|<datasketches.version>2.0.0</datasketches.version>|<datasketches.version>8.0.0</datasketches.version>|' pom.xml
find . -name pom.xml -not -path '*/target/*' -exec sed -i 's|<artifactId>datasketches-hive</artifactId>|<artifactId>datasketches-java</artifactId>|g' {} +
sed -i 's|<zookeeper.version>3.8.4</zookeeper.version>|<zookeeper.version>3.8.6</zookeeper.version>|' pom.xml
find . -name pom.xml -not -path '*/target/*' -exec sed -i \
    -e 's|<ST4.version>4.0.4</ST4.version>|<ST4.version>4.3.4</ST4.version>|' \
    -e 's|<caffeine.version>2.8.4</caffeine.version>|<caffeine.version>3.3.1</caffeine.version>|' \
    {} +
%pom_disable_module packaging standalone-metastore
%pom_disable_module metastore-rest-catalog standalone-metastore
%pom_disable_module metastore-tools standalone-metastore
%pom_remove_dep org.apache.hive:hive-llap-server service/pom.xml
%pom_remove_dep org.springframework.ldap:spring-ldap-core service/pom.xml
%pom_remove_dep org.springframework.ldap:spring-ldap-core standalone-metastore/metastore-common/pom.xml
%pom_remove_dep io.grpc:grpc-netty-shaded standalone-metastore/metastore-common/pom.xml
%pom_remove_dep io.grpc:grpc-protobuf standalone-metastore/metastore-common/pom.xml
%pom_remove_dep io.grpc:grpc-stub standalone-metastore/metastore-common/pom.xml
%pom_remove_dep com.zaxxer:HikariCP standalone-metastore/metastore-common/pom.xml
%pom_remove_dep javolution:javolution standalone-metastore/metastore-common/pom.xml
%pom_remove_dep javolution:javolution common/pom.xml
%pom_remove_dep javolution:javolution ql/pom.xml
%pom_remove_dep javolution:javolution standalone-metastore/metastore-server/pom.xml
%pom_remove_dep javolution:javolution metastore/pom.xml
%pom_remove_dep com.microsoft.sqlserver:mssql-jdbc standalone-metastore/metastore-server/pom.xml
%pom_remove_dep com.oracle.database.jdbc:ojdbc8 standalone-metastore/metastore-server/pom.xml
%pom_remove_dep com.mysql:mysql-connector-j standalone-metastore/metastore-server/pom.xml
%pom_remove_dep org.mariadb.jdbc:mariadb-java-client standalone-metastore/metastore-server/pom.xml
%pom_remove_dep org.postgresql:postgresql standalone-metastore/metastore-server/pom.xml
%pom_remove_dep commons-configuration:commons-configuration ql/pom.xml
%pom_remove_dep org.immutables:value-annotations ql/pom.xml
%pom_remove_dep stax:stax-api ql/pom.xml
%pom_remove_dep org.apache.ivy:ivy ql/pom.xml
%pom_remove_dep com.sun.jersey.contribs:jersey-multipart ql/pom.xml
%pom_remove_dep org.pac4j:pac4j-core standalone-metastore/metastore-server/pom.xml
%pom_remove_dep org.codehaus.groovy:groovy-all ql/pom.xml
%pom_remove_dep com.amazonaws.secretsmanager:aws-secretsmanager-caching-java ql/pom.xml
%pom_remove_dep org.graalvm.js:js ql/pom.xml
%pom_remove_dep org.graalvm.js:js-scriptengine ql/pom.xml
%pom_remove_dep org.apache.atlas:atlas-intg ql/pom.xml
%pom_remove_dep org.apache.atlas:atlas-client-common ql/pom.xml
%pom_remove_dep org.apache.atlas:atlas-client-v2 ql/pom.xml
%pom_remove_dep com.carrotsearch:hppc serde/pom.xml
%pom_remove_dep com.google.flatbuffers:flatbuffers-java serde/pom.xml
%pom_remove_dep org.apache.parquet:parquet-hadoop-bundle serde/pom.xml
%pom_remove_dep net.sf.jpam:jpam common/pom.xml
%pom_remove_dep net.sf.jpam:jpam service/pom.xml
%pom_remove_dep org.apache.logging.log4j:log4j-web common/pom.xml
%pom_remove_dep io.opentelemetry:opentelemetry-api common/pom.xml
%pom_remove_dep io.opentelemetry:opentelemetry-exporter-otlp common/pom.xml
%pom_remove_dep io.opentelemetry:opentelemetry-sdk common/pom.xml
%pom_remove_dep io.opentelemetry:opentelemetry-api service/pom.xml
%pom_remove_dep io.opentelemetry:opentelemetry-exporter-logging service/pom.xml
%pom_remove_dep io.opentelemetry:opentelemetry-exporter-otlp service/pom.xml
find . -name pom.xml -not -path '*/target/*' -exec sed -i 's|<artifactId>log4j-slf4j-impl</artifactId>|<artifactId>log4j-slf4j2-impl</artifactId>|g' {} +
rm -f standalone-metastore/metastore-common/src/main/java/org/apache/hadoop/hive/metastore/grpc/GrpcHiveMetastoreGrpc.java
find . -name pom.xml -not -path '*/target/*' -exec sed -i 's|<dropwizard.version>3.1.0</dropwizard.version>|<dropwizard.version>4.2.37</dropwizard.version>|' {} +
find . -name pom.xml -not -path '*/target/*' -exec sed -i -e 's|<jline.version>3.25.0</jline.version>|<jline.version>3.29.0</jline.version>|' -e 's|<jetty.version>9.4.57.v20241219</jetty.version>|<jetty.version>9.4.58.v20250814</jetty.version>|' {} +
find . -name pom.xml -not -path '*/target/*' -exec sed -i -e 's|<artifactId>parquet-hadoop-bundle</artifactId>|<artifactId>parquet-hadoop</artifactId>|g' -e 's|org.apache.parquet:parquet-hadoop-bundle|org.apache.parquet:parquet-hadoop|g' {} +
# Use the system unshaded Kryo artifact. Hive upstream imports the shaded
# kryo5 package, while openRuyi builds Kryo once as com.esotericsoftware:kryo.
find ql/src/java standalone-metastore/metastore-server/src/main/java -name '*.java' -exec sed -i \
    -e 's|com\.esotericsoftware\.kryo\.kryo5\.objenesis|org.objenesis|g' \
    -e 's|com\.esotericsoftware\.kryo\.kryo5|com.esotericsoftware.kryo|g' {} +
find . -name pom.xml -not -path '*/target/*' -exec sed -i \
    -e 's|<groupId>com\.esotericsoftware\.kryo</groupId>|<groupId>com.esotericsoftware</groupId>|g' \
    -e 's|<artifactId>kryo5</artifactId>|<artifactId>kryo</artifactId>|g' \
    -e 's|com\.esotericsoftware\.kryo:kryo5|com.esotericsoftware:kryo|g' \
    -e 's|<kryo.version>5\.5\.0</kryo.version>|<kryo.version>5.6.2</kryo.version>|' {} +
# Javolution is only used for FastBitSet in grouping-set handling. The JDK
# BitSet API is source-compatible for the methods used here.
find ql/src/java standalone-metastore/metastore-server/src/main/java -name '*.java' -exec sed -i \
    -e 's|import javolution\.util\.FastBitSet;|import java.util.BitSet;|g' \
    -e 's|\bFastBitSet\b|BitSet|g' {} +
%patch -P 2006 -p1
%patch -P 2007 -p1
%patch -P 2008 -p1
%patch -P 2009 -p1
%patch -P 2010 -p1
%patch -P 2011 -p1
%patch -P 2012 -p1
%patch -P 2013 -p1
%patch -P 2014 -p1
%patch -P 2015 -p1
%patch -P 2016 -p1
%patch -P 2017 -p1
%patch -P 2018 -p1
find standalone-metastore/metastore-common/src/gen/thrift/gen-javabean service-rpc/src/gen/thrift/gen-javabean -name '*.java' -exec sed -i 's/protected boolean isOneway()/public boolean isOneway()/g' {} +
find service-rpc/src/gen/thrift/gen-javabean -name '*.java' -exec sed -i '/^@javax.annotation.Generated(/d' {} +
%patch -P 2019 -p1
%patch -P 2020 -p1
%patch -P 2021 -p1
%patch -P 2022 -p1
%patch -P 2023 -p1
%patch -P 2024 -p1
rm -f service/src/java/org/apache/hive/http/LlapServlet.java
%patch -P 2025 -p1
# patch removes the empty parent directory after deleting the PAM security
# classes; the original source transformation left that empty directory in place.
install -d common/src/java/org/apache/hive/http/security
%patch -P 2026 -p1
%patch -P 2027 -p1
%patch -P 2028 -p1
%patch -P 2029 -p1
%patch -P 2030 -p1

install -d packaging/target/generated-resources/licenses
printf '%s
' '<licenses/>' > packaging/target/generated-resources/licenses.xml
printf '%s
' 'License texts for bundled dependencies are provided by their RPM packages.' > packaging/target/generated-resources/licenses/README
%patch -P 2031 -p1

%mvn_package org.apache.hive:hive-jdbc::standalone:%{version} __default

%build
export JAVA_HOME=%{java_home}
%mvn_build -j -f -- -Pdist -Dremoteresources.skip=true

%install
%mvn_install

distribution=packaging/target/apache-hive-%{version}-bin/apache-hive-%{version}-bin
install -d %{buildroot}%{hive_home} %{buildroot}%{_sysconfdir}/hive %{buildroot}%{_bindir}
cp -a "$distribution/bin" "$distribution/lib" "$distribution/scripts" "$distribution/jdbc" %{buildroot}%{hive_home}/
rm -f %{buildroot}%{hive_home}/bin/ext/llap.sh \
    %{buildroot}%{hive_home}/bin/ext/llapstatus.sh \
    %{buildroot}%{hive_home}/bin/ext/llapdump.sh \
    %{buildroot}%{hive_home}/bin/ext/hiveburninclient.sh
rm -rf %{buildroot}%{hive_home}/scripts/llap
cp -a "$distribution/conf/." %{buildroot}%{_sysconfdir}/hive/
ln -rs %{buildroot}%{_sysconfdir}/hive %{buildroot}%{hive_home}/conf
for properties in hive-log4j2.properties hive-exec-log4j2.properties beeline-log4j2.properties; do
    cp -p "%{buildroot}%{_sysconfdir}/hive/$properties.template" \
        "%{buildroot}%{_sysconfdir}/hive/$properties"
done
rm -f %{buildroot}%{_sysconfdir}/hive/llap-*.properties.template
find %{buildroot}%{hive_home} %{buildroot}%{_sysconfdir}/hive \
    -type f -name '*.cmd' -delete
%mvn_subst %{buildroot}%{hive_home}/lib

for command in hive beeline schematool; do
    cat > "%{buildroot}%{_bindir}/$command" <<SCRIPT
#!/bin/sh
export JAVA_HOME=\${JAVA_HOME:-%{java_home}}
export HADOOP_HOME=\${HADOOP_HOME:-%{_libexecdir}/hadoop}
exec %{hive_home}/bin/$command "\$@"
SCRIPT
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done

%check
export JAVA_HOME=%{java_home}
export HADOOP_HOME=%{_libexecdir}/hadoop
"$PWD/packaging/target/apache-hive-%{version}-bin/apache-hive-%{version}-bin/bin/beeline" --help > beeline-help.txt 2>&1 || true
if ! grep -F -- "-u <database url>" beeline-help.txt; then
    cat beeline-help.txt
    exit 1
fi

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE
%config(noreplace) %{_sysconfdir}/hive/
%{_bindir}/hive
%{_bindir}/beeline
%{_bindir}/schematool
%{hive_home}/

%changelog
%autochangelog
