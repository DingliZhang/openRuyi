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
%autosetup -n apache-hive-%{version}-src
python3 - <<'PYHIVEQUALITY'
import pathlib, re
plugins = [
    'apache-rat-plugin',
    'maven-checkstyle-plugin',
    'spotbugs-maven-plugin',
    'maven-enforcer-plugin',
    'maven-javadoc-plugin',
    'maven-source-plugin',
    'cyclonedx-maven-plugin',
    'protoc-jar-maven-plugin',
    'antlr3-maven-plugin',
    'antlr4-maven-plugin',
    'jamon-maven-plugin',
]
for path in pathlib.Path('.').rglob('pom.xml'):
    if 'target' in path.parts:
        continue
    s = path.read_text()
    original = s
    for artifact in plugins:
        pattern = r'(?ms)^\s*<plugin>\s*(?:(?!</plugin>).)*?<artifactId>' + re.escape(artifact) + r'</artifactId>(?:(?!</plugin>).)*?</plugin>\n?'
        s = re.sub(pattern, '', s)
    if s != original:
        path.write_text(s)
PYHIVEQUALITY
python3 - <<'PYHIVEANTRUN'
import pathlib, re
plugin_re = re.compile(r'(?ms)(<plugin>\s*<groupId>org\.apache\.maven\.plugins</groupId>\s*<artifactId>maven-antrun-plugin</artifactId>)(.*?)(</plugin>)')
dep_re = re.compile(r'(?ms)\s*<dependencies>\s*<dependency>\s*<groupId>ant-contrib</groupId>.*?</dependencies>')
changed = 0
for path in pathlib.Path('.').rglob('pom.xml'):
    if 'target' in path.parts:
        continue
    text = path.read_text()
    def fix(match):
        head, body, tail = match.groups()
        body = dep_re.sub('', body)
        if '<version>' not in body[:220]:
            head += '\n          <version>3.1.0</version>'
        return head + body + tail
    updated = plugin_re.sub(fix, text)
    if updated != text:
        path.write_text(updated)
        changed += 1
assert changed
p = 'service/pom.xml'
s = open(p).read()
for line in [
    '                <taskdef classname="org.apache.jasper.JspC" name="jspcompiler" classpathref="maven.compile.classpath"/>\n',
    '                <jspcompiler uriroot="${src.webapps}/hiveserver2" outputdir="${generated.sources}/java" package="org.apache.hive.generated.hiveserver2" webxml="${build.webapps}/hiveserver2/WEB-INF/web.xml"/>\n',
    '                <source>${project.build.directory}/generated-jamon</source>\n',
]:
    assert line in s, line
    s = s.replace(line, '')
open(p, 'w').write(s)
print('antrun-web-template-trim-ok')
PYHIVEANTRUN
python3 - <<'PYHIVEREMOTE'
p = 'pom.xml'
s = open(p).read()
plugin = '\n        <plugin>\n          <groupId>org.apache.maven.plugins</groupId>\n          <artifactId>maven-remote-resources-plugin</artifactId>\n          <version>3.1.0</version>\n          <configuration>\n            <skip>true</skip>\n          </configuration>\n        </plugin>'
marker = s.find('<build>')
plugins = s.find('<plugins>', marker)
if plugins < 0:
    raise SystemExit('root plugins element not found')
s = s[:plugins + len('<plugins>')] + plugin + s[plugins + len('<plugins>'):]
open(p, 'w').write(s)
PYHIVEREMOTE
install -d llap-common/src/gen/protobuf
install -d standalone-metastore/metastore-common/target/generated-sources
%{_libexecdir}/protobuf25/protoc \
    -Istandalone-metastore/metastore-common/src/main/protobuf/org/apache/hadoop/hive/metastore \
    --java_out=standalone-metastore/metastore-common/target/generated-sources \
    standalone-metastore/metastore-common/src/main/protobuf/org/apache/hadoop/hive/metastore/*.proto
%{_libexecdir}/protobuf25/protoc -Illap-common/src/protobuf --java_out=llap-common/src/gen/protobuf llap-common/src/protobuf/*.proto
install -d ql/target/generated-sources/java
%{_libexecdir}/protobuf25/protoc -Iql/src/protobuf/java --java_out=ql/target/generated-sources/java ql/src/protobuf/java/*.proto
python3 - <<'PYHIVEANTLR4VER'
from pathlib import Path
for filename, key in [('pom.xml', 'antlr4.version'), ('standalone-metastore/pom.xml', 'antlr.version')]:
    p = Path(filename)
    s = p.read_text()
    old = f'<{key}>4.9.3</{key}>'
    assert old in s
    p.write_text(s.replace(old, f'<{key}>4.13.1</{key}>', 1))
print('antlr4-version-ok')
PYHIVEANTLR4VER
python3 - <<'PYHIVEHPLSQLSRC'
p = 'hplsql/pom.xml'
s = open(p).read()
plugin = '''      <plugin>
        <groupId>org.codehaus.mojo</groupId>
        <artifactId>build-helper-maven-plugin</artifactId>
        <executions>
          <execution>
            <id>add-source</id>
            <phase>generate-sources</phase>
            <goals><goal>add-source</goal></goals>
            <configuration>
              <sources><source>${project.build.directory}/generated-sources/antlr4</source></sources>
            </configuration>
          </execution>
        </executions>
      </plugin>
'''
marker = '  <build>' + chr(10) + '    <plugins>' + chr(10)
assert marker in s
s = s.replace(marker, marker + plugin, 1)
open(p, 'w').write(s)
print('hplsql-source-root-ok')
PYHIVEHPLSQLSRC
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
python3 - <<'PYHIVEPROTOCSRC'
p = 'llap-common/pom.xml'
s = open(p).read()
old = '<source>src/gen/thrift/gen-javabean</source>'
new = '<source>src/gen/thrift/gen-javabean</source><source>src/gen/protobuf</source>'
if old not in s:
    raise SystemExit('llap build-helper source not found')
s = s.replace(old, new, 1)
open(p, 'w').write(s)
PYHIVEPROTOCSRC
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
python3 - <<'PYHIVEJJWT'
from pathlib import Path
p = Path('llap-common/src/java/org/apache/hadoop/hive/llap/security/LlapExtClientJwtHelper.java')
s = p.read_text()
s = s.replace('.setSubject(LLAP_JWT_SUBJECT)', '.subject(LLAP_JWT_SUBJECT)')
s = s.replace('.setIssuedAt(new Date())', '.issuedAt(new Date())')
s = s.replace('.setId(UUID.randomUUID().toString())', '.id(UUID.randomUUID().toString())')
old = ('    return Jwts.parser()\n'
       '        .setSigningKey(jwtSecretProvider.getDecryptionSecret())\n'
       '        .parseClaimsJws(jwt);')
new = ('    return Jwts.parser()\n'
       '        .verifyWith((javax.crypto.SecretKey) jwtSecretProvider.getDecryptionSecret())\n'
       '        .build()\n'
       '        .parseSignedClaims(jwt);')
if old in s:
    s = s.replace(old, new, 1)
assert '.setSigningKey' not in s
assert '.parseSignedClaims' in s
p.write_text(s)
print('jjwt-api-patch-ok')
PYHIVEJJWT
python3 - <<'PYHIVEDS'
from pathlib import Path
p = Path('ql/src/java/org/apache/hadoop/hive/ql/exec/DataSketchesFunctions.java')
s = p.read_text()
for call in ('registerHll();', 'registerCpc();', 'registerKll();', 'registerTheta();',
             'registerTuple();', 'registerQuantiles();', 'registerFrequencies();'):
    s = s.replace('    ' + call + '\n', '')
start = s.index('  private void registerHll() {')
end = s.rindex('\n}')
s = s[:start] + s[end:]
assert 'org.apache.datasketches.hive' not in s
assert 'registerHll' not in s
p.write_text(s)
print('datasketches-hive-adapter-trimmed')
PYHIVEDS
python3 - <<'PYHIVEATLAS'
from pathlib import Path

def replace_method(text, signature, body):
    start = text.index(signature)
    open_brace = text.index('{', start)
    depth = 0
    pos = open_brace
    while True:
        if text[pos] == '{':
            depth += 1
        elif text[pos] == '}':
            depth -= 1
            if depth == 0:
                end = pos + 1
                break
        pos += 1
    return text[:start] + signature + '\n' + body + '\n  }' + text[end:]

for path in [
    'ql/src/java/org/apache/hadoop/hive/ql/exec/repl/AtlasDumpTask.java',
    'ql/src/java/org/apache/hadoop/hive/ql/exec/repl/AtlasDumpWork.java',
    'ql/src/java/org/apache/hadoop/hive/ql/exec/repl/AtlasLoadTask.java',
    'ql/src/java/org/apache/hadoop/hive/ql/exec/repl/AtlasLoadWork.java',
]:
    Path(path).unlink()
atlas_dir = Path('ql/src/java/org/apache/hadoop/hive/ql/exec/repl/atlas')
for child in atlas_dir.glob('*.java'):
    child.unlink()
atlas_dir.rmdir()

tf = Path('ql/src/java/org/apache/hadoop/hive/ql/exec/TaskFactory.java')
s = tf.read_text()
s = s.replace('import org.apache.hadoop.hive.ql.exec.repl.AtlasDumpTask;\n', '')
s = s.replace('import org.apache.hadoop.hive.ql.exec.repl.AtlasLoadTask;\n', '')
s = s.replace('    taskvec.add(new TaskTuple<AtlasDumpWork>(AtlasDumpWork.class, AtlasDumpTask.class));\n', '')
s = s.replace('    taskvec.add(new TaskTuple<AtlasLoadWork>(AtlasLoadWork.class, AtlasLoadTask.class));\n', '')
assert 'AtlasDumpTask' not in s and 'AtlasLoadTask' not in s
tf.write_text(s)

rd = Path('ql/src/java/org/apache/hadoop/hive/ql/exec/repl/ReplDumpTask.java')
s = rd.read_text()
s = replace_method(s, '  private boolean shouldDumpAtlasMetadata() {', '    return false;')
s = replace_method(s, '  private void addAtlasDumpTask(boolean bootstrap, Path prevHiveDumpDir) {',
                   '    // Atlas metadata replication is not available in this build.')
assert 'new AtlasDumpWork' not in s
rd.write_text(s)

rl = Path('ql/src/java/org/apache/hadoop/hive/ql/exec/repl/ReplLoadTask.java')
s = rl.read_text()
s = replace_method(s, '  private boolean shouldLoadAtlasMetadata() {', '    return false;')
s = replace_method(s, '  private void addAtlasLoadTask() throws HiveException {',
                   '    // Atlas metadata replication is not available in this build.')
assert 'new AtlasLoadWork' not in s
rl.write_text(s)
print('atlas-replication-trimmed')
PYHIVEATLAS
python3 - <<'PYHIVEATLASIMPL'
from pathlib import Path
import shutil
p = Path('ql/src/java/org/apache/hadoop/hive/ql/exec/repl/atlas')
if p.exists():
    shutil.rmtree(p)
PYHIVEATLASIMPL
python3 - <<'PYHIVERANGERTRIM'
from pathlib import Path
import shutil
p = Path('ql/src/java/org/apache/hadoop/hive/ql/exec/repl/ranger')
if p.exists():
    shutil.rmtree(p)
PYHIVERANGERTRIM
python3 - <<'PYHIVEHEAVYTRIM'
from pathlib import Path

def rmmethod(t, sig, body):
    a=t.index(sig); b=t.index('{',a); d=0
    for i in range(b,len(t)):
        d += (t[i]=='{')-(t[i]=='}')
        if d==0: return t[:a]+sig+'\n'+body+'\n  }'+t[i+1:]
    raise RuntimeError('unclosed')

p=Path('ql/src/java/org/apache/hadoop/hive/ql/metadata/PartitionTree.java')
s=p.read_text()
for x in ('import com.oracle.truffle.js.scriptengine.GraalJSScriptEngine;\n','import org.graalvm.polyglot.Context;\n','import javax.script.ScriptException;\n'): s=s.replace(x,'')
s=rmmethod(s,'  List<Partition> getPartitionsByFilter(final String filter) throws MetaException {','    if (filter == null || filter.isEmpty()) {\n      return new ArrayList<>(parts.values());\n    }\n    throw new MetaException("JavaScript partition expression filtering requires GraalVM, which is not available in this build");')
a=s.index('        case BY_EXPR:\n'); b=s.index('        default:',a)
s=s[:a]+'        case BY_EXPR:\n          throw new MetaException("JavaScript partition expression filtering requires GraalVM, which is not available in this build");\n'+s[b:]
assert 'GraalJSScriptEngine' not in s and 'org.graalvm' not in s
p.write_text(s)

Path('ql/src/java/org/apache/hadoop/hive/ql/secrets/AWSSecretsManagerSecretSource.java').unlink()
svc=Path('ql/src/main/resources/META-INF/services/org.apache.hadoop.hive.ql.secrets.SecretSource')
svc.write_text('\n'.join(x for x in svc.read_text().splitlines() if 'AWSSecretsManagerSecretSource' not in x)+'\n')

p=Path('ql/src/java/org/apache/hadoop/hive/ql/util/DependencyResolver.java')
s=p.read_text().replace('import groovy.grape.Grape;\n','').replace('import groovy.lang.GroovyClassLoader;\n','')
s=rmmethod(s,'  private List<URI> grab(Map<String, Object> dependencies) throws IOException {','    throw new IOException("Remote dependency download requires Groovy Grape, which is not available in this build");')
assert 'groovy.' not in s
p.write_text(s)
print('heavy-optional-trimmed')
PYHIVEHEAVYTRIM
python3 - <<'PYHIVEPAC4J'
from pathlib import Path
p = Path('standalone-metastore/metastore-server/src/main/java/org/apache/hadoop/hive/metastore/ServletSecurity.java')
s = p.read_text()
for line in [
    'import org.pac4j.core.context.JEEContext;\n',
    'import org.pac4j.core.credentials.TokenCredentials;\n',
    'import org.pac4j.core.credentials.extractor.BearerAuthExtractor;\n',
    'import java.util.Optional;\n',
]:
    s = s.replace(line, '')
old = '''  private String extractBearerToken(HttpServletRequest request,
                                    HttpServletResponse response) {
    BearerAuthExtractor extractor = new BearerAuthExtractor();
    Optional<TokenCredentials> tokenCredentials = extractor.extract(new JEEContext(
        request, response));
    return tokenCredentials.map(TokenCredentials::getToken).orElse(null);
  }
'''
new = '''  private String extractBearerToken(HttpServletRequest request,
                                    HttpServletResponse response) {
    String authorization = request.getHeader("Authorization");
    if (authorization == null) {
      return null;
    }
    String prefix = "Bearer ";
    if (!authorization.regionMatches(true, 0, prefix, 0, prefix.length())) {
      return null;
    }
    String token = authorization.substring(prefix.length()).trim();
    return token.isEmpty() ? null : token;
  }
'''
assert old in s, 'Bearer extraction anchor not found'
s = s.replace(old, new, 1)
assert 'org.pac4j' not in s and 'TokenCredentials' not in s
p.write_text(s)
PYHIVEPAC4J
python3 - <<'PYHIVELLAPZKTRIM'
from pathlib import Path
# The reduced Hadoop client artifact intentionally does not carry Hadoop's
# ZooKeeper-backed delegation-token secret manager. Secure LLAP token signing
# therefore cannot be provided in this bootstrap build; fail that optional
# production path explicitly while retaining the injectable signing interface.
Path('llap-common/src/java/org/apache/hadoop/hive/llap/security/SecretManager.java').unlink()

p = Path('llap-common/src/java/org/apache/hadoop/hive/llap/security/LlapSignerImpl.java')
s = p.read_text()
old = '''  public LlapSignerImpl(Configuration conf, String clusterId) {
    // TODO: create this centrally in HS2 case
    assert UserGroupInformation.isSecurityEnabled();
    secretManager = SecretManager.createSecretManager(conf, clusterId);
  }
'''
new = '''  public LlapSignerImpl(Configuration conf, String clusterId) {
    secretManager = null;
    throw new UnsupportedOperationException(
        "ZooKeeper-backed secure LLAP token signing is not available in this build");
  }
'''
assert old in s
s = s.replace(old, new, 1)
assert 'SecretManager.createSecretManager' not in s
p.write_text(s)

p = Path('llap-client/src/java/org/apache/hadoop/hive/llap/security/LlapTokenLocalClientImpl.java')
s = p.read_text()
s = s.replace('  private final SecretManager secretManager;\n\n', '')
old = '''  public LlapTokenLocalClientImpl(Configuration conf, String clusterId) {
    // TODO: create this centrally in HS2 case
    secretManager = SecretManager.createSecretManager(conf, clusterId);
  }
'''
new = '''  public LlapTokenLocalClientImpl(Configuration conf, String clusterId) {
    throw new UnsupportedOperationException(
        "ZooKeeper-backed secure LLAP delegation tokens are not available in this build");
  }
'''
assert old in s
s = s.replace(old, new, 1)
start = s.index('  @Override\n  public Token<LlapTokenIdentifier> createToken')
end = s.index('\n  @Override\n  public void close()', start)
s = s[:start] + '''  @Override
  public Token<LlapTokenIdentifier> createToken(String appId, String user, boolean isSignatureRequired)
      throws IOException {
    throw new IOException("ZooKeeper-backed secure LLAP delegation tokens are not available in this build");
  }
''' + s[end:]
start = s.index('  @Override\n  public void close()')
end = s.index('\n}', start)
s = s[:start] + '''  @Override
  public void close() {
  }
''' + s[end:]
assert 'SecretManager' not in s
p.write_text(s)
print('llap-zk-secret-manager-trimmed')
PYHIVELLAPZKTRIM
python3 - <<'PYHIVESAMLTRIM'
from pathlib import Path
import shutil

def remove_method(text, signature):
    start = text.index(signature)
    brace = text.index('{', start)
    depth = 0
    for i in range(brace, len(text)):
        if text[i] == '{':
            depth += 1
        elif text[i] == '}':
            depth -= 1
            if depth == 0:
                end = i + 1
                while end < len(text) and text[end] in ' \t\r\n':
                    end += 1
                return text[:start] + text[end:]
    raise AssertionError('unclosed method: ' + signature)

p = Path('service/src/java/org/apache/hive/service/cli/thrift/ThriftHttpServlet.java')
s = p.read_text()
for line in [
    'import org.apache.hive.service.auth.saml.HiveSaml2Client;\n',
    'import org.apache.hive.service.auth.saml.HiveSamlRelayStateStore;\n',
    'import org.apache.hive.service.auth.saml.HiveSamlUtils;\n',
    'import org.apache.hive.service.auth.saml.HttpSamlAuthenticationException;\n',
    'import org.apache.hive.service.auth.saml.HiveSamlAuthTokenGenerator;\n',
    'import org.pac4j.core.context.JEEContext;\n',
    'import org.pac4j.core.credentials.TokenCredentials;\n',
    'import org.pac4j.core.credentials.extractor.BearerAuthExtractor;\n',
    'import java.util.Optional;\n',
]:
    assert line in s, line
    s = s.replace(line, '')
old = '''          } else if (isAuthTypeEnabled(request, HiveAuthConstants.AuthTypes.SAML)) {
            // check if this request needs a SAML redirect
            String authHeader = request.getHeader(HttpAuthUtils.AUTHORIZATION);
            if ((authHeader == null || authHeader.isEmpty()) && needsRedirect(request, response)) {
              doSamlRedirect(request, response);
              return;
            } else if(authHeader.toLowerCase().startsWith(HttpAuthUtils.BASIC.toLowerCase())) {
              // fall back to password based authentication if the header starts with Basic
              clientUserName = doPasswdAuth(request, authType.getPasswordBasedAuthStr());
            } else {
              // redirect is not needed. Do SAML auth.
              clientUserName = doSamlAuth(request, response);
            }
'''
new = '''          } else if (isAuthTypeEnabled(request, HiveAuthConstants.AuthTypes.SAML)) {
            throw new HttpAuthenticationException("SAML authentication is not available in this build");
'''
assert old in s
s = s.replace(old, new, 1)
for signature in [
    '  private boolean needsRedirect(HttpServletRequest request,',
    '  private void doSamlRedirect(HttpServletRequest request, HttpServletResponse response)',
    '  private String doSamlAuth(HttpServletRequest request, HttpServletResponse response)',
]:
    s = remove_method(s, signature)
old = '''    if (this.authType.isEnabled(HiveAuthConstants.AuthTypes.SAML) &&
        authType == HiveAuthConstants.AuthTypes.SAML &&
        (StringUtils.isNotEmpty(request.getHeader(HiveSamlUtils.SSO_TOKEN_RESPONSE_PORT)) ||
        hasAuthScheme(request, HttpAuthUtils.BEARER) && !hasJWT(request))) {
      // X-Hive-Token-Response-Port header or "Authorization: Bearer <SAML TOKEN>" scheme
      // indicates SAML authentication.
      return true;
    }
'''
assert old in s
s = s.replace(old, '', 1)
old = '''  private String extractBearerToken(HttpServletRequest request,
      HttpServletResponse response) {
    BearerAuthExtractor extractor = new BearerAuthExtractor();
    Optional<TokenCredentials> tokenCredentials = extractor.extract(new JEEContext(
        request, response));
    return tokenCredentials.map(TokenCredentials::getToken).orElse(null);
  }
'''
new = '''  private String extractBearerToken(HttpServletRequest request,
      HttpServletResponse response) {
    String authorization = request.getHeader(HttpAuthUtils.AUTHORIZATION);
    if (authorization == null) {
      return null;
    }
    String prefix = HttpAuthUtils.BEARER + " ";
    if (!authorization.regionMatches(true, 0, prefix, 0, prefix.length())) {
      return null;
    }
    String token = authorization.substring(prefix.length()).trim();
    return token.isEmpty() ? null : token;
  }
'''
assert old in s
s = s.replace(old, new, 1)
assert 'org.pac4j' not in s and 'HiveSaml' not in s and 'TokenCredentials' not in s
p.write_text(s)

p = Path('service/src/java/org/apache/hive/service/cli/thrift/ThriftHttpCLIService.java')
s = p.read_text()
for line in [
    'import org.apache.hive.service.auth.saml.HiveSamlHttpServlet;\n',
    'import org.apache.hive.service.auth.saml.HiveSamlUtils;\n',
]:
    assert line in s, line
    s = s.replace(line, '')
old = '''      if (AuthType.isSamlAuthMode(hiveConf)) {
        String ssoPath = HiveSamlUtils.getCallBackPath(hiveConf);
        context.addServlet(new ServletHolder(new HiveSamlHttpServlet(hiveConf)), ssoPath);
      }
'''
assert old in s
s = s.replace(old, '', 1)
assert 'HiveSaml' not in s
p.write_text(s)
p = Path('service/src/java/org/apache/hive/service/server/HiveServer2.java')
s = p.read_text()
s = s.replace('import org.apache.hive.service.auth.saml.HiveSaml2Client;\n', '')
old = '''    if (hiveConf != null && AuthType.isSamlAuthMode(hiveConf)) {
      // this is mostly for testing purposes to make sure that SAML client is
      // reinitialized after a HS2 is restarted.
      HiveSaml2Client.shutdown();
    }

'''
assert old in s
s = s.replace(old, '', 1)
# The Jetty JSP implementation is only needed for the optional web UI home page.
s = s.replace('import javax.servlet.jsp.JspFactory;\n', '')
old = '''          if (JspFactory.getDefaultFactory() == null) {
            // Set the default JspFactory to avoid NPE while opening the home page
            JspFactory.setDefaultFactory(new org.apache.jasper.runtime.JspFactoryImpl());
          }
'''
assert old in s
s = s.replace(old, '', 1)
assert 'HiveSaml2Client' not in s and 'org.apache.jasper' not in s
p.write_text(s)
p = Path('service/src/java/org/apache/hive/service/server/HiveServer2.java')
s = p.read_text()
for line in [
    'import org.apache.hive.service.servlet.QueryProfileServlet;\n',
    '          webServer.addServlet("query_page", "/query_page.html", QueryProfileServlet.class);\n',
]:
    assert line in s, line
    s = s.replace(line, '')
p.write_text(s)
Path('service/src/java/org/apache/hive/service/servlet/QueryProfileServlet.java').unlink()
shutil.rmtree('service/src/jamon')
# JPAM is a small JNI wrapper around libpam. Keep the bootstrap build pure Java
# and make the optional PAM mode fail explicitly.
Path('service/src/java/org/apache/hive/service/auth/PamAuthenticationProviderImpl.java').unlink()
p = Path('service/src/java/org/apache/hive/service/auth/AuthenticationProviderFactory.java')
s = p.read_text()
old = '''    } else if (authMethod == AuthMethods.PAM) {
      return new PamAuthenticationProviderImpl((conf == null) ? AuthMethods.PAM.getConf() : conf);
'''
new = '''    } else if (authMethod == AuthMethods.PAM) {
      throw new AuthenticationException("PAM authentication is not available in this build");
'''
assert old in s
s = s.replace(old, new, 1)
assert 'PamAuthenticationProviderImpl' not in s
p.write_text(s)
saml_dir = Path('service/src/java/org/apache/hive/service/auth/saml')
for child in saml_dir.iterdir():
    if child.name not in {'HiveSamlUtils.java', 'HttpSamlAuthenticationException.java'}:
        child.unlink()
print('saml-and-jsp-trimmed')
PYHIVESAMLTRIM
python3 - <<'PYHIVEBEELINETERM'
from pathlib import Path
p = Path('beeline/src/java/org/apache/hive/beeline/BeeLine.java')
s = p.read_text()
old = '      terminal = TerminalBuilder.builder().system(true).dumb(false).streams(System.in, System.err).build();'
nl = chr(10)
new = '      try {' + nl + '        terminal = TerminalBuilder.builder().system(true).dumb(false).streams(System.in, System.err).build();' + nl + '      } catch (IllegalStateException e) {' + nl + '        terminal = TerminalBuilder.builder().system(true).dumb(true).streams(System.in, System.err).build();' + nl + '      }'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s)
print('beeline-terminal-fallback-added')
PYHIVEBEELINETERM
python3 - <<'PYHIVEQLTRIM'

from pathlib import Path
# Remove optional Ranger replication tasks whose REST/model implementation was trimmed.
for name in ['RangerDenyTask.java', 'RangerDumpTask.java', 'RangerLoadTask.java']:
    Path('ql/src/java/org/apache/hadoop/hive/ql/exec/repl/' + name).unlink()
p = Path('ql/src/java/org/apache/hadoop/hive/ql/exec/TaskFactory.java')
s = p.read_text()
for line in [
    'import org.apache.hadoop.hive.ql.exec.repl.RangerLoadTask;\n',
    'import org.apache.hadoop.hive.ql.exec.repl.RangerDumpTask;\n',
    'import org.apache.hadoop.hive.ql.exec.repl.RangerDenyTask;\n',
    '    taskvec.add(new TaskTuple<RangerDumpWork>(RangerDumpWork.class, RangerDumpTask.class));\n',
    '    taskvec.add(new TaskTuple<RangerLoadWork>(RangerLoadWork.class, RangerLoadTask.class));\n',
    '    taskvec.add(new TaskTuple<RangerDenyWork>(RangerDenyWork.class, RangerDenyTask.class));\n',
]:
    assert line in s, line
    s = s.replace(line, '')
p.write_text(s)
p = Path('ql/src/java/org/apache/hadoop/hive/ql/exec/repl/ReplLoadTask.java')
s = p.read_text()
old = '''    if (RANGER_AUTHORIZER.equalsIgnoreCase(conf.getVar(HiveConf.ConfVars.REPL_AUTHORIZATION_PROVIDER_SERVICE))) {
      LOG.info("Adding Ranger Deny Policy Task for {} ", work.dbNameToLoadIn);
      RangerDenyWork rangerDenyWork = new RangerDenyWork(new Path(work.getDumpDirectory()), work.getSourceDbName(),
              work.dbNameToLoadIn, work.getMetricCollector());
      if (childTasks == null) {
        childTasks = new ArrayList<>();
      }
      childTasks.add(TaskFactory.get(rangerDenyWork, conf));
    } else {
'''
new = '''    if (RANGER_AUTHORIZER.equalsIgnoreCase(conf.getVar(HiveConf.ConfVars.REPL_AUTHORIZATION_PROVIDER_SERVICE))) {
      throw new SemanticException("Ranger replication integration is not available in this build");
    } else {
'''
assert old in s
s = s.replace(old, new, 1)
p.write_text(s)
# Dynamic Groovy compilation is an optional legacy command and the Groovy compiler is not bundled.
p = Path('ql/src/java/org/apache/hadoop/hive/ql/processors/CompileProcessor.java')
s = p.read_text()
for line in [
    'import org.apache.tools.ant.BuildException;\n',
    'import org.apache.tools.ant.Project;\n',
    'import org.apache.tools.ant.types.Path;\n',
    'import org.codehaus.groovy.ant.Groovyc;\n',
]:
    assert line in s, line
    s = s.replace(line, '')
start = s.index('  CommandProcessorResponse compile(SessionState ss) throws CommandProcessorException {')
brace = s.index('{', start)
depth = 0
end = None
for i in range(brace, len(s)):
    if s[i] == '{': depth += 1
    elif s[i] == '}':
        depth -= 1
        if depth == 0:
            end = i + 1
            break
assert end
replacement = '''  CommandProcessorResponse compile(SessionState ss) throws CommandProcessorException {
    throw new CommandProcessorException("Dynamic Groovy compilation is not available in this build");
  }
'''
s = s[:start] + replacement + s[end:]
assert 'Groovyc' not in s
p.write_text(s)
# Caffeine's getIfPresent is generically typed by cache key.
p = Path('ql/src/java/org/apache/hadoop/hive/ql/metadata/client/MetaStoreClientCacheUtils.java')
s = p.read_text()
old = '      return c.getIfPresent(k);\n'
assert old in s
s = s.replace(old, '      return c.getIfPresent((CacheKey) k);\n', 1)
p.write_text(s)
# Remove remaining references to trimmed Atlas/LLAP optional integrations.
p = Path('ql/src/java/org/apache/hadoop/hive/ql/exec/TaskFactory.java')
s = p.read_text()
for line in [
    'import org.apache.hadoop.hive.ql.exec.repl.AtlasDumpTask;\n',
    'import org.apache.hadoop.hive.ql.exec.repl.AtlasDumpWork;\n',
    'import org.apache.hadoop.hive.ql.exec.repl.AtlasLoadTask;\n',
    'import org.apache.hadoop.hive.ql.exec.repl.AtlasLoadWork;\n',
    '    taskvec.add(new TaskTuple<AtlasDumpWork>(AtlasDumpWork.class, AtlasDumpTask.class));\n',
    '    taskvec.add(new TaskTuple<AtlasLoadWork>(AtlasLoadWork.class, AtlasLoadTask.class));\n',
]:
    s = s.replace(line, '')
p.write_text(s)
p = Path('ql/src/java/org/apache/hadoop/hive/ql/plan/ReplTxnWork.java')
s = p.read_text().replace('import com.google.inject.internal.cglib.core.$MethodInfoTransformer;\n', '')
p.write_text(s)
Path('ql/src/java/org/apache/hadoop/hive/llap/LlapOutputFormatService.java').unlink()
p = Path('ql/src/java/org/apache/hadoop/hive/llap/LlapOutputFormat.java')
s = p.read_text()
old = '''    try {
      return LlapOutputFormatService.get().<K,V>getWriter(job.get(LLAP_OF_ID_KEY));
    } catch (InterruptedException e) {
      throw new IOException(e);
    }
'''
assert old in s
s = s.replace(old, '    throw new IOException("LLAP output streaming is not available in this build");\n', 1)
p.write_text(s)
print('ql-replication-groovy-cache-patch-ok')
PYHIVEQLTRIM
python3 - <<'PYHIVETHRIFTGEN'
import pathlib, re
# The checked-in metastore bindings were generated by an older Thrift
# compiler. Thrift 0.22 ProcessFunction and AsyncProcessFunction carry
# separate argument/result type parameters and require an empty result
# instance factory. Derive those types from the generated method bodies.
def add_empty_result(middle, args, result_struct):
    marker = ('public ' + args + ' getEmptyArgsInstance() {\n'
              '        return new ' + args + '();\n'
              '      }\n')
    insert = (marker + '\n'
              '      public ' + result_struct + ' getEmptyResultInstance() {\n'
              '        return new ' + result_struct + '();\n'
              '      }\n')
    if marker not in middle:
        raise RuntimeError('getEmptyArgsInstance body not found')
    return middle.replace(marker, insert, 1)

sync_pattern = re.compile(
    r'public static class (\w+)<I extends Iface> extends org\.apache\.thrift\.ProcessFunction<I, (\w+_args)> \{\n'
    r'(.*?)public (\w+_result) getResult\(', re.S)
def fix_sync(match):
    args = match.group(2)
    middle = match.group(3)
    result_struct = match.group(4)
    middle = add_empty_result(middle, args, result_struct)
    return ('public static class ' + match.group(1) +
            '<I extends Iface> extends org.apache.thrift.ProcessFunction<I, ' +
            args + ', ' + result_struct + '> {\n' + middle +
            'public ' + result_struct + ' getResult(')

async_pattern = re.compile(
    r'public static class (\w+)<I extends AsyncIface> extends org\.apache\.thrift\.AsyncProcessFunction<I, (\w+_args), (.+?)> \{\n'
    r'(.*?)public void start\(', re.S)
def fix_async(match):
    cls = match.group(1)
    args = match.group(2)
    callback_result = match.group(3)
    middle = match.group(4)
    result_struct = cls + '_result'
    middle = add_empty_result(middle, args, result_struct)
    return ('public static class ' + cls +
            '<I extends AsyncIface> extends org.apache.thrift.AsyncProcessFunction<I, ' +
            args + ', ' + callback_result + ', ' + result_struct + '> {\n' +
            middle + 'public void start(')

for path in (p for root in [pathlib.Path('standalone-metastore/metastore-common/src/gen/thrift/gen-javabean'), pathlib.Path('service-rpc/src/gen/thrift/gen-javabean')] for p in root.rglob('*.java')):
    s = path.read_text()
    s, sync_count = sync_pattern.subn(fix_sync, s)
    s, async_count = async_pattern.subn(fix_async, s)
    if sync_count or async_count:
        path.write_text(s)
PYHIVETHRIFTGEN
find standalone-metastore/metastore-common/src/gen/thrift/gen-javabean service-rpc/src/gen/thrift/gen-javabean -name '*.java' -exec sed -i 's/protected boolean isOneway()/public boolean isOneway()/g' {} +
find service-rpc/src/gen/thrift/gen-javabean -name '*.java' -exec sed -i '/^@javax.annotation.Generated(/d' {} +
python3 - <<'PYHIVETHRIFTMAPS'
import pathlib, re
for path in (p for root in [pathlib.Path('standalone-metastore/metastore-common/src/gen/thrift/gen-javabean'), pathlib.Path('service-rpc/src/gen/thrift/gen-javabean')] for p in root.rglob('*.java')):
    s = path.read_text()
    s = re.sub(
        r'ProcessFunction<I, \? extends\s+org\.apache\.thrift\.TBase>',
        'ProcessFunction<I, ? extends org.apache.thrift.TBase, ? extends org.apache.thrift.TBase>',
        s)
    s = re.sub(
        r'AsyncProcessFunction<I, \? extends\s+org\.apache\.thrift\.TBase\s*,\s*\?>',
        'AsyncProcessFunction<I, ? extends org.apache.thrift.TBase, ?, ? extends org.apache.thrift.TBase>',
        s)
    path.write_text(s)
PYHIVETHRIFTMAPS
python3 - <<'PYHIVETHRIFTUUID'
from pathlib import Path
base = Path('serde/src/java/org/apache/hadoop/hive/serde2/thrift')

p = base / 'TBinarySortableProtocol.java'
s = p.read_text()
if 'import java.util.UUID;' not in s:
    s = s.replace('import java.util.Properties;\n', 'import java.util.Properties;\nimport java.util.UUID;\n', 1)
if 'public void writeUuid(UUID uuid)' not in s:
    needle = '''  public void writeI64(long i64) throws TException {
    i64out[0] = (byte) (0xff & ((i64 >> 56) ^ 0x80));
    i64out[1] = (byte) (0xff & (i64 >> 48));
    i64out[2] = (byte) (0xff & (i64 >> 40));
    i64out[3] = (byte) (0xff & (i64 >> 32));
    i64out[4] = (byte) (0xff & (i64 >> 24));
    i64out[5] = (byte) (0xff & (i64 >> 16));
    i64out[6] = (byte) (0xff & (i64 >> 8));
    i64out[7] = (byte) (0xff & (i64));
    writeRawBytes(nonNullByte, 0, 1);
    writeRawBytes(i64out, 0, 8);
  }
'''
    assert needle in s, 'binary writeI64 anchor not found'
    s = s.replace(needle, needle + '''
  @Override
  public void writeUuid(UUID uuid) throws TException {
    writeI64(uuid.getMostSignificantBits());
    writeI64(uuid.getLeastSignificantBits());
  }
''', 1)
if 'public UUID readUuid()' not in s:
    needle = '''  public long readI64() throws TException {
    if (readIsNull()) {
      return 0;
    }
    readRawAll(i64rd, 0, 8);
    return ((long) ((i64rd[0] ^ 0x80) & 0xff) << 56)
        | ((long) (i64rd[1] & 0xff) << 48) | ((long) (i64rd[2] & 0xff) << 40)
        | ((long) (i64rd[3] & 0xff) << 32) | ((long) (i64rd[4] & 0xff) << 24)
        | ((long) (i64rd[5] & 0xff) << 16) | ((long) (i64rd[6] & 0xff) << 8)
        | ((i64rd[7] & 0xff));
  }
'''
    assert needle in s, 'binary readI64 anchor not found'
    s = s.replace(needle, needle + '''
  @Override
  public UUID readUuid() throws TException {
    return new UUID(readI64(), readI64());
  }
''', 1)
p.write_text(s)

p = base / 'TCTLSeparatedProtocol.java'
s = p.read_text()
if 'import java.util.UUID;' not in s:
    s = s.replace('import java.util.StringTokenizer;\n', 'import java.util.StringTokenizer;\nimport java.util.UUID;\n', 1)
if 'public void writeUuid(UUID uuid)' not in s:
    needle = '''  public void writeI64(long i64) throws TException {
    writeString(String.valueOf(i64));
  }
'''
    assert needle in s, 'ctl writeI64 anchor not found'
    s = s.replace(needle, needle + '''
  @Override
  public void writeUuid(UUID uuid) throws TException {
    writeString(uuid == null ? null : uuid.toString());
  }
''', 1)
if 'public UUID readUuid()' not in s:
    needle = '''  public long readI64() throws TException {
    String val = readString();
    lastPrimitiveWasNullFlag = val == null;
    try {
      return val == null || val.isEmpty() ? 0 : Long.parseLong(val);
    } catch (NumberFormatException e) {
      lastPrimitiveWasNullFlag = true;
      return 0;
    }
  }
'''
    assert needle in s, 'ctl readI64 anchor not found'
    s = s.replace(needle, needle + '''
  @Override
  public UUID readUuid() throws TException {
    String val = readString();
    lastPrimitiveWasNullFlag = val == null;
    try {
      return val == null || val.isEmpty() ? null : UUID.fromString(val);
    } catch (IllegalArgumentException e) {
      lastPrimitiveWasNullFlag = true;
      return null;
    }
  }
''', 1)
p.write_text(s)
print('uuid-protocol-patch-ok')
PYHIVETHRIFTUUID
python3 - <<'PYHIVEJETBRAINS'
from pathlib import Path
p = Path('standalone-metastore/metastore-client/pom.xml')
s = p.read_text()
if '<artifactId>annotations</artifactId>' not in s:
    dep = ('    <dependency>\n'
           '      <groupId>org.jetbrains</groupId>\n'
           '      <artifactId>annotations</artifactId>\n'
           '      <version>26.0.2</version>\n'
           '    </dependency>\n')
    marker = '    <!-- test scope dependencies -->\n'
    assert marker in s, 'metastore-client dependency insertion point not found'
    p.write_text(s.replace(marker, dep + marker, 1))
print('jetbrains-annotations-patch-ok')
PYHIVEJETBRAINS
python3 - <<'PYHIVEMETRICSJMXDEP'
from pathlib import Path
p = Path('standalone-metastore/metastore-common/pom.xml')
s = p.read_text()
if '<artifactId>metrics-jmx</artifactId>' not in s:
    dep = '    <dependency>\n      <groupId>io.dropwizard.metrics</groupId>\n      <artifactId>metrics-jmx</artifactId>\n    </dependency>\n'
    old = '    <dependency>\n      <groupId>io.dropwizard.metrics</groupId>\n      <artifactId>metrics-jvm</artifactId>'
    s = s.replace(old, dep + old, 1)
    p.write_text(s)
PYHIVEMETRICSJMXDEP
python3 - <<'PYHIVEMETRICS4'
from pathlib import Path
p = Path('standalone-metastore/metastore-common/src/main/java/org/apache/hadoop/hive/common/metrics/metrics2/JmxMetricsReporter.java')
s = p.read_text().replace('import com.codahale.metrics.JmxReporter;', 'import com.codahale.metrics.jmx.JmxReporter;')
p.write_text(s)
PYHIVEMETRICS4
python3 - <<'PYHIVEMETASTORECOMPAT'
from pathlib import Path
p = Path('standalone-metastore/metastore-server/pom.xml')
s = p.read_text()
if '<artifactId>checker-qual</artifactId>' not in s:
    dep = ('    <dependency>\n'
           '      <groupId>org.checkerframework</groupId>\n'
           '      <artifactId>checker-qual</artifactId>\n'
           '      <version>3.12.0</version>\n'
           '    </dependency>\n')
    marker = '    <!-- test scope dependencies -->\n'
    assert marker in s, 'metastore-server dependency insertion point not found'
    p.write_text(s.replace(marker, dep + marker, 1))
p = Path('standalone-metastore/metastore-server/src/main/java/org/apache/hadoop/hive/metastore/metrics/Metrics.java')
s = p.read_text().replace('import com.codahale.metrics.JmxReporter;', 'import com.codahale.metrics.jmx.JmxReporter;')
p.write_text(s)
p = Path('standalone-metastore/metastore-server/src/main/java/org/apache/hadoop/hive/metastore/TUGIBasedProcessor.java')
s = p.read_text()
s = s.replace('org.apache.thrift.ProcessFunction<Iface, ? extends  TBase>',
              'org.apache.thrift.ProcessFunction<Iface, ? extends TBase, ? extends TBase>')
s = s.replace('ProcessFunction<Iface, ? extends  TBase> fn',
              'ProcessFunction<Iface, ? extends TBase, ? extends TBase> fn')
assert 'ProcessFunction<Iface, ? extends TBase, ? extends TBase>' in s
p.write_text(s)
p = Path('standalone-metastore/metastore-server/src/main/java/org/apache/hadoop/hive/metastore/datasource/DbCPDataSourceProvider.java')
s = p.read_text()
repl = {
 'BaseObjectPoolConfig.DEFAULT_MIN_EVICTABLE_IDLE_DURATION.toMillis()': 'BaseObjectPoolConfig.DEFAULT_MIN_EVICTABLE_IDLE_TIME_MILLIS',
 'BaseObjectPoolConfig.DEFAULT_DURATION_BETWEEN_EVICTION_RUNS.toMillis()': 'BaseObjectPoolConfig.DEFAULT_TIME_BETWEEN_EVICTION_RUNS_MILLIS',
 'BaseObjectPoolConfig.DEFAULT_SOFT_MIN_EVICTABLE_IDLE_DURATION.toMillis()': 'BaseObjectPoolConfig.DEFAULT_SOFT_MIN_EVICTABLE_IDLE_TIME_MILLIS',
 'objectPool.setMinEvictableIdleDuration(Duration.ofMillis(evictionTimeMillis));': 'objectPool.setMinEvictableIdleTimeMillis(evictionTimeMillis);',
 'objectPool.setDurationBetweenEvictionRuns(Duration.ofMillis(timeBetweenEvictionRuns));': 'objectPool.setTimeBetweenEvictionRunsMillis(timeBetweenEvictionRuns);',
 'objectPool.setSoftMinEvictableIdleDuration(Duration.ofMillis(softMinEvictableIdleTimeMillis));': 'objectPool.setSoftMinEvictableIdleTimeMillis(softMinEvictableIdleTimeMillis);',
 'objectPool.setDurationBetweenEvictionRuns(Duration.ofMillis(30 * 1000));': 'objectPool.setTimeBetweenEvictionRunsMillis(30 * 1000);',
 'objectPool.setSoftMinEvictableIdleDuration(Duration.ofMillis(600 * 1000));': 'objectPool.setSoftMinEvictableIdleTimeMillis(600 * 1000);',
}
for old, new in repl.items():
    assert old in s, old
    s = s.replace(old, new)
p.write_text(s)
print('metastore-compat-patch-ok')
PYHIVEMETASTORECOMPAT
rm -f service/src/java/org/apache/hive/http/LlapServlet.java
python3 - <<'PYHIVEOPTIONALTRIM'
from pathlib import Path
import re
root=Path('.')
# Remove optional OpenTelemetry exporter path.
for rel in [
 'common/src/java/org/apache/hadoop/hive/common/OTELJavaMetrics.java',
 'common/src/java/org/apache/hadoop/hive/common/OTELUtils.java',
 'service/src/java/org/apache/hive/service/servlet/OTELExporter.java',
 'common/src/java/org/apache/hive/http/security/PamAuthenticator.java',
 'common/src/java/org/apache/hive/http/security/PamConstraint.java',
 'common/src/java/org/apache/hive/http/security/PamConstraintMapping.java',
 'common/src/java/org/apache/hive/http/security/PamLoginService.java',
 'common/src/java/org/apache/hive/http/security/PamUserIdentity.java',
]:
 p=root/rel
 assert p.exists(),rel
 p.unlink()

p=root/'service/src/java/org/apache/hive/service/server/HiveServer2.java'
s=p.read_text()
for line in ['import org.apache.hadoop.hive.common.OTELUtils;\n','import org.apache.hive.http.security.PamAuthenticator;\n','import org.apache.hive.service.servlet.OTELExporter;\n','  private PamAuthenticator pamAuthenticator;\n','  private OTELExporter otelExporter;\n']:
 assert line in s,line
 s=s.replace(line,'')
s, n = re.subn(r'  @VisibleForTesting\n  public HiveServer2\(PamAuthenticator pamAuthenticator\) \{.*?\n  \}\n\n', '', s, count=1, flags=re.S)
assert n==1,'pam constructor'
s, n = re.subn(r'  @VisibleForTesting\n  public void setPamAuthenticator\(PamAuthenticator pamAuthenticator\) \{.*?\n  \}\n\n', '', s, count=1, flags=re.S)
assert n==1,'pam setter'
s=s.replace('hiveConf, cliService, pamAuthenticator);','hiveConf, cliService);')
s=s.replace('HiveConf hiveConf, CLIService cliService, PamAuthenticator pamAuthenticator) throws IOException','HiveConf hiveConf, CLIService cliService) throws IOException')
start=s.index('    if (hiveConf.getBoolVar(ConfVars.HIVE_SERVER2_WEBUI_USE_PAM)) {')
end=s.index('    return builder;',start)
s=s[:start]+'    if (hiveConf.getBoolVar(ConfVars.HIVE_SERVER2_WEBUI_USE_PAM)) {\n      throw new IllegalArgumentException("PAM WebUI authentication is not supported in this build");\n    }\n    \n'+s[end:]
start=s.index('    long otelExporterFrequency =')
end=s.index('    // Add a shutdown hook',start)
s=s[:start]+s[end:]
s, n = re.subn(r'\n    if \(otelExporter != null\) \{\n      otelExporter\.interrupt\(\);\n    \}\n', '\n', s, count=1)
assert n==1,'otel shutdown'
for line in s.splitlines():
    if 'OTEL' in line or 'PamAuthenticator' in line: print('leftover',line)
assert 'OTELUtils' not in s and 'OTELExporter' not in s and 'PamAuthenticator' not in s
p.write_text(s)

p=root/'common/src/java/org/apache/hive/http/HttpServer.java'
s=p.read_text()
for line in [
 'import org.apache.hive.http.security.PamAuthenticator;\n',
 'import org.apache.hive.http.security.PamConstraint;\n',
 'import org.apache.hive.http.security.PamConstraintMapping;\n',
 'import org.apache.hive.http.security.PamLoginService;\n',
 'import org.eclipse.jetty.security.ConstraintMapping;\n',
 'import org.eclipse.jetty.security.ConstraintSecurityHandler;\n',
 'import org.eclipse.jetty.security.LoginService;\n',
]:
 assert line in s,line
 s=s.replace(line,'')
# Collections is only used by the removed PAM constraint mapping.
s=s.replace('import java.util.Collections;\n','')
for line in ['    private boolean usePAM;\n','    private PamAuthenticator pamAuthenticator;\n']:
 assert line in s,line
 s=s.replace(line,'')
s, n = re.subn(r'    public Builder setUsePAM\(boolean usePAM\) \{.*?\n    \}\n\n', '', s, count=1, flags=re.S)
assert n==1,'setUsePAM'
s, n = re.subn(r'    public Builder setPAMAuthenticator\(PamAuthenticator pamAuthenticator\)\{.*?\n    \}\n\n', '', s, count=1, flags=re.S)
assert n==1,'setPAMAuthenticator'
s, n = re.subn(r'  /\*\*\n   \* Secure the web server with PAM\.\n   \*/\n  void setupPam\(Builder b, Handler handler\) \{.*?\n  \}\n\n', '', s, count=1, flags=re.S)
assert n==1,'setupPam'
s, n = re.subn(r'    if \(b\.usePAM\) \{\n      setupPam\(b, portHandlerWrapper\);\n    \}\n\n', '', s, count=1)
assert n==1,'usePAM block'
assert 'Pam' not in s and 'usePAM' not in s
p.write_text(s)
print('optional-patch-ok')
PYHIVEOPTIONALTRIM
python3 - <<'PYHIVEREFLECTIONTRIM'
from pathlib import Path
import re
p = Path('common/src/java/org/apache/hive/common/util/ReflectionUtil.java')
s = p.read_text()
s = s.replace('import org.mockito.internal.util.reflection.InstanceField;\n', '')
s, n = re.subn(r'\n  public static List<InstanceField> allDeclaredFieldsOf\(Object testInstance\) \{.*?\n  \}\n(?=\})', '\n', s, count=1, flags=re.S)
assert n == 1, 'ReflectionUtil InstanceField method not found'
assert 'InstanceField' not in s
p.write_text(s)
print('reflection-patch-ok')
PYHIVEREFLECTIONTRIM
python3 - <<'PYHIVELDAPENCODE'
from pathlib import Path

method = '''
  /**
   * Encodes a value for use inside an LDAP search filter, as specified by
   * RFC 4515. This replaces the single Spring LDAP helper used by Hive.
   */
  public static String filterEncode(String value) {
    if (value == null) {
      return null;
    }
    String slash = new String(new char[] {92});
    StringBuilder result = new StringBuilder(value.length());
    for (int i = 0; i < value.length(); i++) {
      char c = value.charAt(i);
      switch (c) {
        case 92:
          result.append(slash).append("5c");
          break;
        case '(':
          result.append(slash).append("28");
          break;
        case ')':
          result.append(slash).append("29");
          break;
        case '*':
          result.append(slash).append("2a");
          break;
        case 0:
          result.append(slash).append("00");
          break;
        default:
          result.append(c);
      }
    }
    return result.toString();
  }

'''
for name in [
    'standalone-metastore/metastore-common/src/main/java/org/apache/hadoop/hive/metastore/ldap',
    'service/src/java/org/apache/hive/service/auth/ldap']:
    utils = Path(name) / 'LdapUtils.java'
    s = utils.read_text()
    if 'filterEncode(String value)' not in s:
        marker = '  public static String extractBaseDn(String dn) {'
        if marker not in s:
            raise SystemExit('LdapUtils insertion point missing in ' + str(utils))
        s = s.replace(marker, method + chr(10) + marker, 1)
        utils.write_text(s)
    search = Path(name) / 'LdapSearch.java'
    s = search.read_text()
    s = s.replace('import org.springframework.ldap.support.LdapEncoder;\n', '')
    s = s.replace('LdapEncoder.filterEncode(userDn)', 'LdapUtils.filterEncode(userDn)')
    if 'springframework' in s or 'LdapEncoder' in s:
        raise SystemExit('Spring LDAP reference remains in ' + str(search))
    search.write_text(s)
PYHIVELDAPENCODE
python3 - <<'PYHIVELLAPSERVER'
p = 'service/src/java/org/apache/hive/service/server/HiveServer2.java'
s = open(p).read()
s = s.replace('import org.apache.hive.http.LlapServlet;\n', '')
s = s.replace('          builder.addServlet("llap", LlapServlet.class);\n', '')
if 'LlapServlet' in s:
    raise SystemExit('LlapServlet references remain')
open(p, 'w').write(s)
PYHIVELLAPSERVER
python3 - <<'PYHIVETRIMDEPS'
import pathlib, re
# Runtime database drivers, disabled handler artifacts, test-only cluster
# artifacts, benchmarks, and pure pom-only parent dependencies are not part of
# the basic Derby/Beeline bootstrap path.
targets = {
    ('com.microsoft.sqlserver', 'mssql-jdbc'),
    ('com.mysql', 'mysql-connector-j'),
    ('com.oracle.database.jdbc', 'ojdbc8'),
    ('org.mariadb.jdbc', 'mariadb-java-client'),
    ('org.postgresql', 'postgresql'),
    ('org.apache.hbase', 'hbase-common'),
    ('org.apache.hadoop', 'hadoop-yarn-server-resourcemanager'),
    ('org.apache.hadoop', 'hadoop-yarn-server-tests'),
    ('org.apache.tez', 'tez-tests'),
    ('org.mockito', 'mockito-core'),
    ('org.openjdk.jmh', 'jmh-core'),
    ('org.openjdk.jmh', 'jmh-generator-annprocess'),
    ('org.apache.maven.plugins', 'maven-jxr-plugin'),
    ('org.apache.curator', 'apache-curator'),
    ('org.apache.santuario', 'xmlsec'),
    ('org.pac4j', 'pac4j-saml-opensamlv3'),
    ('org.eclipse.jetty', 'apache-jsp'),
    ('org.jamon', 'jamon-runtime'),
}
for path in pathlib.Path('.').rglob('pom.xml'):
    if 'target' in path.parts:
        continue
    s = path.read_text()
    original = s
    for group, artifact in sorted(targets):
        pattern = (r'(?ms)^\s*<dependency>\s*(?:(?!</dependency>).)*?<groupId>' + re.escape(group) +
                   r'</groupId>(?:(?!</dependency>).)*?<artifactId>' + re.escape(artifact) +
                   r'</artifactId>(?:(?!</dependency>).)*?</dependency>\n?')
        s = re.sub(pattern, '', s)
    # Mini-cluster test jars are compile-scoped upstream only because the
    # production shim exposes a MiniDFS helper. They are not part of a server.
    test_classifier_artifacts = {'hadoop-hdfs', 'hadoop-mapreduce-client-jobclient'}
    dep_pattern = re.compile(r'(?ms)^\s*<dependency>.*?</dependency>\n?')
    def drop_test_classifier(match):
        block = match.group(0)
        if '<classifier>tests</classifier>' in block and any(
                '<artifactId>' + artifact + '</artifactId>' in block
                for artifact in test_classifier_artifacts):
            return ''
        return block
    s = dep_pattern.sub(drop_test_classifier, s)
    # HCatalog is disabled, including references in the distribution assembly.
    pattern = (r'(?ms)^\s*<dependency>\s*(?:(?!</dependency>).)*?<groupId>org\.apache\.hive\.hcatalog</groupId>'
               r'(?:(?!</dependency>).)*?</dependency>\n?')
    s = re.sub(pattern, '', s)
    if s != original:
        path.write_text(s)
PYHIVETRIMDEPS
python3 - <<'PYHIVEMINIDFS'
from pathlib import Path
p = Path('shims/0.23/src/main/java/org/apache/hadoop/hive/shims/Hadoop23Shims.java')
s = p.read_text()
s = s.replace('import org.apache.hadoop.hdfs.MiniDFSCluster;\n', '')
s = s.replace('import org.apache.hadoop.hdfs.MiniDFSNNTopology;\n', '')
s = s.replace('import org.apache.hadoop.mapred.MiniMRCluster;\n', '')
s = s.replace('import org.apache.tez.test.MiniTezCluster;\n', '')
# MiniMR and mini-Tez are test-cluster integrations. Keep local Tez mode,
# but make distributed test-cluster factories explicitly unsupported.
mr_start = s.index('  /**\n   * Returns a shim to wrap MiniMrCluster')
mr_end = s.index('  @Override\n  public HadoopShims.MiniMrShim getLocalMiniTezCluster', mr_start)
mr_replacement = """  @Override
  public MiniMrShim getMiniMrCluster(Configuration conf, int numberOfTaskTrackers,
                                     String nameNode, int numDir) throws IOException {
    throw new UnsupportedOperationException(\"MiniMR is not supported in this build\");
  }

  public static class MiniMrShim implements HadoopShims.MiniMrShim {
    public MiniMrShim() {
    }

    public MiniMrShim(Configuration conf, int numberOfTaskTrackers,
                      String nameNode, int numDir) throws IOException {
      throw new UnsupportedOperationException(\"MiniMR is not supported in this build\");
    }

    @Override
    public int getJobTrackerPort() throws UnsupportedOperationException {
      throw new UnsupportedOperationException(\"No JobTracker is available in this build\");
    }

    @Override
    public void shutdown() throws IOException {
    }

    @Override
    public void setupConfiguration(Configuration conf) {
    }
  }

"""
s = s[:mr_start] + mr_replacement + s[mr_end:]
tez_start = s.index('  /**\n   * Returns a shim to wrap MiniMrTez')
tez_end = s.index('  private void configureImpersonation(Configuration conf)', tez_start)
tez_replacement = """  @Override
  public MiniMrShim getMiniTezCluster(Configuration conf, int numberOfTaskTrackers,
      String nameNode, boolean usingLlap) throws IOException {
    throw new UnsupportedOperationException(\"MiniTez is not supported in this build\");
  }

"""
s = s[:tez_start] + tez_replacement + s[tez_end:]
import re
assert not re.search(r'\bMiniMRCluster\b', s)
assert not re.search(r'\bMiniTezCluster\b', s)
start = s.index('  @Override\n  public HadoopShims.MiniDFSShim getMiniDfs(Configuration conf,')
end = s.index('  private volatile HCatHadoopShims hcatShimInstance;', start)
replacement = """  @Override
  public HadoopShims.MiniDFSShim getMiniDfs(Configuration conf,
      int numDataNodes,
      boolean format,
      String[] racks) throws IOException {
    throw new UnsupportedOperationException(\"MiniDFS is not supported in this build\");
  }

  @Override
  public HadoopShims.MiniDFSShim getMiniDfs(Configuration conf,
      int numDataNodes,
      boolean format,
      String[] racks,
      boolean isHA) throws IOException {
    throw new UnsupportedOperationException(\"MiniDFS is not supported in this build\");
  }

"""
s = s[:start] + replacement + s[end:]
assert 'MiniDFSCluster' not in s
assert 'MiniDFSNNTopology' not in s
p.write_text(s)
PYHIVEMINIDFS

install -d packaging/target/generated-resources/licenses
printf '%s
' '<licenses/>' > packaging/target/generated-resources/licenses.xml
printf '%s
' 'License texts for bundled dependencies are provided by their RPM packages.' > packaging/target/generated-resources/licenses/README
python3 - <<'PYHIVEASSEMBLYTRIM'
from pathlib import Path
p = Path('packaging/src/main/assembly/bin.xml')
lines = p.read_text().splitlines(keepends=True)
out=[];i=0
while i < len(lines):
    if '<dependencySet>' in lines[i]:
        j=i+1
        while j < len(lines) and '</dependencySet>' not in lines[j]: j+=1
        block=''.join(lines[i:j+1])
        remove = ('<include>org.apache.hive:hive-contrib' in block
                  or '<include>org.apache.hive.hcatalog:' in block)
        if not remove: out.extend(lines[i:j+1])
        i=j+1
    else:
        out.append(lines[i]);i+=1
s=''.join(out)
assert 'hive-hcatalog-core' not in s
assert 'hive-contrib</include>' not in s
p.write_text(s)
# The RPM consumes the main bin assembly. The separate Beeline-only tarball is
# not needed and its strict filter still references optional transitive jars.
p = Path('packaging/pom.xml')
s = p.read_text()
start = s.index('              <execution>\n                <id>assemble-beeline</id>')
end = s.index('              </execution>', start) + len('              </execution>')
s = s[:start] + s[end:]
assert 'assemble-beeline' not in s
p.write_text(s)
print('assembly-trimmed')
PYHIVEASSEMBLYTRIM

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
