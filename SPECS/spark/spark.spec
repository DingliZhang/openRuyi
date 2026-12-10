# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global spark_home   %{_libexecdir}/spark
%global java_home    %{_libdir}/jvm/java-25-openjdk

Name:           spark
Version:        4.1.4
Release:        %autorelease
Summary:        Distributed data processing and analytics engine
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://spark.apache.org/
VCS:            git:https://github.com/apache/spark.git
#!RemoteAsset:  sha256:54092b3bb507c2bb1ceec1032bec775d7f6abe024249a6227a7f8366bac46aab
Source0:        https://archive.apache.org/dist/spark/spark-%{version}/spark-%{version}.tgz

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:34)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-runtime)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.13.18)
BuildRequires:  mvn(org.scala-lang:scala-library:2.13.18)
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
BuildRequires:  mvn(org.slf4j:jul-to-slf4j) = 2.0.17
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j2-impl) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-layout-template-json) = 2.24.3
BuildRequires:  mvn(org.apache.xbean:xbean-asm9-shaded) = 4.28
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-scala_2.13) = 2.21.2
BuildRequires:  mvn(org.clapper:classutil_2.13) = 1.5.1
BuildRequires:  mvn(org.apache.ivy:ivy) = 2.5.3
BuildRequires:  mvn(oro:oro) = 2.0.8
BuildRequires:  mvn(org.fusesource.leveldbjni:leveldbjni-all) = 1.8
BuildRequires:  mvn(org.rocksdb:rocksdbjni) = 9.8.4
BuildRequires:  mvn(io.netty:netty-all) = 4.2.7.Final
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core) = 4.2.37
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap) = 1.3.0
BuildRequires:  mvn(org.apache.commons:commons-crypto) = 1.1.0
BuildRequires:  mvn(com.ibm.icu:icu4j) = 77.1
BuildRequires:  mvn(com.esotericsoftware:kryo-shaded) = 4.0.3
BuildRequires:  mvn(org.objenesis:objenesis) = 3.4
BuildRequires:  mvn(com.twitter:chill-java) = 0.10.0
BuildRequires:  mvn(com.twitter:chill_2.13) = 0.10.0
BuildRequires:  mvn(com.google.crypto.tink:tink) = 1.16.0
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin) = 0.6.1
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin) = 3.1.0
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  protobuf25-compiler
BuildRequires:  mvn(org.antlr:antlr4) = 4.13.1
BuildRequires:  mvn(org.antlr:antlr4-runtime) = 4.13.1
BuildRequires:  mvn(org.scala-lang.modules:scala-parallel-collections_2.13) = 1.2.0
BuildRequires:  mvn(org.scala-lang.modules:scala-xml_2.13) = 2.5.0
BuildRequires:  mvn(org.json4s:json4s-jackson_2.13) = 4.0.7
BuildRequires:  mvn(com.ning:compress-lzf) = 1.1.2
BuildRequires:  mvn(com.clearspring.analytics:stream) = 2.9.8
BuildRequires:  mvn(at.yawk.lz4:lz4-java) = 1.10.4
BuildRequires:  mvn(io.dropwizard.metrics:metrics-jvm) = 4.2.37
BuildRequires:  mvn(io.dropwizard.metrics:metrics-json) = 4.2.37
BuildRequires:  mvn(io.dropwizard.metrics:metrics-graphite) = 4.2.37
BuildRequires:  mvn(io.dropwizard.metrics:metrics-jmx) = 4.2.37
BuildRequires:  pickle
BuildRequires:  py4j
BuildRequires:  mvn(io.jsonwebtoken:jjwt-api) = 0.12.6
BuildRequires:  mvn(io.jsonwebtoken:jjwt-impl) = 0.12.6
BuildRequires:  mvn(io.jsonwebtoken:jjwt-jackson) = 0.12.6
BuildRequires:  mvn(org.apache.avro:avro:1.11.4)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api) = 5.0.0
BuildRequires:  mvn(org.eclipse.jetty:jetty-client) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-http) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-proxy) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-security) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-server) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-util) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-util-ajax) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-io) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-alpn-client) = 11.0.26
BuildRequires:  mvn(org.eclipse.jetty:jetty-jmx) = 11.0.26
BuildRequires:  mvn(javax.servlet:javax.servlet-api) = 4.0.1
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api) = 3.0.0
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-common) = 3.0.18
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-client) = 3.0.18
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-server) = 3.0.18
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet-core) = 3.0.18
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet) = 3.0.18
BuildRequires:  mvn(com.github.luben:zstd-jni)

Requires:       hadoop
Requires:       java-25-openjdk-headless

%description
Apache Spark provides distributed SQL, streaming, and general data
processing. This bootstrap package includes the Spark submission client,
SparkPi example, and YARN integration. SQL, streaming, MLlib, GraphX, and
Spark Connect are not part of this reduced build.

%prep
%autosetup -n spark-%{version}
%pom_remove_plugin -r :maven-bundle-plugin
%pom_remove_dep -r org.spark-project.spark:unused
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r org.codehaus.mojo:build-helper-maven-plugin
%pom_remove_plugin org.codehaus.mojo:build-helper-maven-plugin common/network-yarn || true
%pom_remove_plugin org.apache.maven.plugins:maven-antrun-plugin common/network-yarn || true
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :scalastyle-maven-plugin
%pom_remove_plugin -r :maven-checkstyle-plugin
%pom_xpath_set pom:properties/pom:exec-maven-plugin.version 3.1.0
%pom_remove_plugin -r :antlr4-maven-plugin
%pom_remove_plugin -r :scalatest-maven-plugin
%pom_remove_dep -r io.netty:netty-transport-native-epoll
%pom_remove_dep -r io.netty:netty-transport-native-kqueue
%pom_remove_dep -r io.netty:netty-tcnative-boringssl-static
%pom_remove_dep -r com.google.protobuf:protobuf-java-util
%pom_change_dep -r org.lz4:lz4-java at.yawk.lz4:lz4-java
%pom_remove_dep -r org.apache.avro:avro-mapred
%pom_remove_dep -r org.eclipse.jetty:jetty-plus
%pom_remove_dep -r org.eclipse.jetty:jetty-servlets
%pom_remove_dep -r org.apache.curator:curator-recipes
%pom_remove_dep -r org.apache.zookeeper:zookeeper
%pom_remove_dep -r org.xerial.snappy:snappy-java
%pom_remove_dep -r org.glassfish.jersey.inject:jersey-hk2
%pom_disable_module graphx
%pom_disable_module mllib
%pom_disable_module mllib-local
python3 - <<'PYEOF'
import re
p = 'examples/pom.xml'
s = open(p).read()
s = re.sub(r'(?ms)\s*<dependency>\s*<groupId>com\.github\.scopt</groupId>\s*<artifactId>scopt_\$\{scala\.binary\.version\}</artifactId>.*?</dependency>', '\n', s)
open(p, 'w').write(s)
PYEOF
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='exec-maven-plugin']" assembly/pom.xml
python3 - <<'PYEOF'
import os
import re
import shutil
# The Breeze/Netlib closure is outside this bootstrap.  Keep GraphX and MLlib
# out of the reduced reactor and remove references to those reactor artifacts.
for path in [p for p in __import__('glob').glob('**/pom.xml', recursive=True)]:
    s = open(path).read()
    s2 = re.sub(r'(?ms)\s*<dependency>\s*<groupId>org\.apache\.spark</groupId>\s*<artifactId>spark-(?:mllib|mllib-local|graphx)_\$\{scala\.binary\.version\}</artifactId>.*?</dependency>', '\n', s)
    if s2 != s:
        open(path, 'w').write(s2)
# The reduced Hadoop client does not expose the optional RM proxy helper.
p = 'resource-managers/yarn/src/main/scala/org/apache/spark/deploy/yarn/YarnRMClient.scala'
s = open(p).read()
s = s.replace('val proxies = WebAppUtils.getProxyHostsAndPortsForAmFilter(conf)',
              'val proxies = java.util.Collections.emptyList[String]()')
open(p, 'w').write(s)

# The reduced Hadoop webapp library does not provide the Hamlet HTML classes
# used by this copied YARN proxy helper.  Emit the small redirect and error
# pages directly instead.
p = 'resource-managers/yarn/src/main/java/org/apache/spark/deploy/yarn/ProxyUtils.java'
open(p, 'w').write(r"""
package org.apache.spark.deploy.yarn;

import jakarta.servlet.ServletException;
import jakarta.servlet.ServletRequest;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.io.PrintWriter;

import org.apache.spark.internal.SparkLogger;
import org.apache.spark.internal.SparkLoggerFactory;

public class ProxyUtils {
  private static final SparkLogger LOG = SparkLoggerFactory.getLogger(ProxyUtils.class);
  public static final String E_HTTP_HTTPS_ONLY =
      "This filter only works for HTTP/HTTPS";
  public static final String LOCATION = "Location";

  public static void sendRedirect(HttpServletRequest request,
      HttpServletResponse response,
      String target)
      throws IOException {
    LOG.debug("Redirecting {} {} to {}",
          request.getMethod(),
          request.getRequestURI(),
          target);
    String location = response.encodeRedirectURL(target);
    response.setStatus(HttpServletResponse.SC_FOUND);
    response.setHeader(LOCATION, location);
    response.setContentType("text/html");
    PrintWriter writer = response.getWriter();
    writer.write("<html><head><title>Moved</title></head><body>");
    writer.write("<h1>Moved</h1><div>Content has moved <a href=\"" + location + "\">here</a></div>");
    writer.write("</body></html>");
    writer.close();
  }

  public static void notFound(HttpServletResponse resp, String message)
      throws IOException {
    resp.setStatus(HttpServletResponse.SC_NOT_FOUND);
    resp.setContentType("text/html");
    PrintWriter writer = resp.getWriter();
    writer.write("<html><body><h1>" + message + "</h1></body></html>");
    writer.close();
  }

  public static void rejectNonHttpRequests(ServletRequest req) throws
      ServletException {
    if (!(req instanceof HttpServletRequest)) {
      throw new ServletException(E_HTTP_HTTPS_ONLY);
    }
  }
}
""")

# The YARN module still declares Jetty helper artifacts with a SYSTEM version.
for path in [p for p in __import__('glob').glob('**/pom.xml', recursive=True)]:
    s = open(path).read()
    s2 = re.sub(r'(?ms)\s*<dependency>\s*<groupId>org\.eclipse\.jetty</groupId>\s*<artifactId>jetty-(?:plus|servlets)</artifactId>.*?</dependency>', '\n', s)
    if s2 != s:
        open(path, 'w').write(s2)
# Keep only the SparkPi examples required by the package smoke test.  This
# avoids the SQL, streaming, Kafka, MLlib, and GraphX example dependency closure.
keep = {'SparkPi.scala', 'JavaSparkPi.java'}
for root in ['examples/src/main/java', 'examples/src/main/scala']:
    if not os.path.isdir(root):
        continue
    for dirpath, dirnames, filenames in os.walk(root, topdown=False):
        for filename in filenames:
            if filename not in keep:
                os.unlink(os.path.join(dirpath, filename))
        if not os.listdir(dirpath):
            os.rmdir(dirpath)

# SQL is outside this bootstrap reactor, so use the core-only Pi examples.
p = 'examples/src/main/scala/org/apache/spark/examples/SparkPi.scala'
s = open(p).read()
s = s.replace('import org.apache.spark.sql.SparkSession', 'import org.apache.spark.{SparkConf, SparkContext}')
s = s.replace('    val spark = SparkSession\n      .builder()\n      .appName("Spark Pi")\n      .getOrCreate()\n', '    val spark = new SparkContext(new SparkConf().setAppName("Spark Pi"))\n')
s = s.replace('spark.sparkContext.parallelize', 'spark.parallelize')
open(p, 'w').write(s)
p = 'examples/src/main/java/org/apache/spark/examples/JavaSparkPi.java'
s = open(p).read()
s = s.replace('import org.apache.spark.sql.SparkSession;', 'import org.apache.spark.SparkConf;')
s = s.replace('    SparkSession spark = SparkSession\n      .builder()\n      .appName("JavaSparkPi")\n      .getOrCreate();\n\n    JavaSparkContext jsc = new JavaSparkContext(spark.sparkContext());\n', '    JavaSparkContext jsc = new JavaSparkContext(\n        new SparkConf().setAppName("JavaSparkPi"));\n')
s = s.replace('    spark.stop();', '    jsc.stop();')
open(p, 'w').write(s)

# Reduce the reactor to the modules needed by core Spark, SparkPi, the launcher,
# assembly, and YARN.  SQL/Arrow, streaming, connect, Kafka, Avro, protobuf,
# and REPL support are outside this bootstrap package.
root_pom = 'pom.xml'
text = open(root_pom).read()
for module in [
    'tools', 'streaming', 'sql/api', 'sql/catalyst', 'sql/core', 'sql/hive',
    'sql/pipelines', 'sql/connect/server', 'sql/connect/common',
    'sql/connect/client/jdbc', 'sql/connect/client/jvm', 'repl',
    'connector/kafka-0-10-token-provider', 'connector/kafka-0-10',
    'connector/kafka-0-10-assembly', 'connector/kafka-0-10-sql',
    'connector/avro', 'connector/protobuf', 'sql/hive-thriftserver',
]:
    text = re.sub(r'\s*<module>' + re.escape(module) + r'</module>', '', text)
open(root_pom, 'w').write(text)

artifact_pattern = re.compile(
    r'(?ms)\s*<dependency>\s*<groupId>org\.apache\.spark</groupId>\s*'
    r'<artifactId>spark-(?:streaming|sql|hive|repl|connect|avro|protobuf|sql-kafka-0-10|streaming-kafka-0-10)[^<]*</artifactId>.*?</dependency>')
for path in [p for p in __import__('glob').glob('**/pom.xml', recursive=True)]:
    text = open(path).read()
    updated = artifact_pattern.sub('\n', text)
    if updated != text:
        open(path, 'w').write(updated)
PYEOF

python3 - <<'PYEOF'
import re
p = 'pom.xml'
s = open(p).read()
s = re.sub(r'(?ms)^\s*<plugin>\s*<groupId>org\.antipathy</groupId>\s*<artifactId>mvn-scalafmt_.*?</plugin>\s*', '', s)
open(p, 'w').write(s)
PYEOF
%pom_remove_plugin -r :cyclonedx-maven-plugin
sed -i \
    -e 's|<artifactId>maven-bundle-plugin</artifactId>|<artifactId>maven-bundle-plugin</artifactId>|' \
    pom.xml
python3 - <<'PYEOF'
p = 'pom.xml'
s = open(p).read()
s = s.replace('<properties>', '<properties>\n    <version.maven-remote-resources-plugin>3.1.0</version.maven-remote-resources-plugin>', 1)
open(p, 'w').write(s)
PYEOF

# The zinc-free Scala compiler analyses but does not emit bytecode for Java
# sources. Run javac once after Scala compilation so mixed Java/Scala modules
# still contain their Java classes.
python3 - <<'PYEOF'
import re
p = 'pom.xml'
s = open(p).read()
pattern = re.compile(r'(<plugin>\s*<groupId>org\.apache\.maven\.plugins</groupId>\s*<artifactId>maven-compiler-plugin</artifactId>\s*<version>[^<]+</version>)(\s*<configuration>)', re.S)
execution = """
          <executions>
            <execution>
              <id>java-compile-after-scala</id>
              <phase>process-classes</phase>
              <goals>
                <goal>compile</goal>
              </goals>
              <configuration>
                <skipMain>false</skipMain>
              </configuration>
            </execution>
          </executions>"""
s, count = pattern.subn(lambda match: match.group(1) + execution + match.group(2), s, count=1)
if count != 1:
    raise SystemExit('maven-compiler-plugin insertion point not found')
open(p, 'w').write(s)
PYEOF
rm -f .mvn/extensions.xml

# Generate the SQL parser with the source-built ANTLR tool.  The upstream
# Maven plugin is only a thin wrapper around org.antlr.v4.Tool; invoking the
# tool directly avoids another plugin dependency closure.
antlr_tool=$(xmvn-resolve org.antlr:antlr4:4.13.1)
antlr_runtime=$(xmvn-resolve org.antlr:antlr4-runtime:4.13.1)
antlr3_runtime=$(xmvn-resolve org.antlr:antlr-runtime:3.5.3)
st4=$(xmvn-resolve org.antlr:ST4:4.3.4)
treelayout=$(xmvn-resolve org.abego.treelayout:org.abego.treelayout.core:1.0.3)
icu=$(xmvn-resolve com.ibm.icu:icu4j:77.1)
antlr_cp="$antlr_tool:$antlr_runtime:$antlr3_runtime:$st4:$treelayout:$icu"
antlr_src=sql/api/src/main/antlr4/org/apache/spark/sql/catalyst/parser
antlr_out=target/generated-antlr
antlr_java=sql/api/src/main/java/org/apache/spark/sql/catalyst/parser
install -d "$antlr_out" "$antlr_java"
java -cp "$antlr_cp" org.antlr.v4.Tool \
    -visitor -package org.apache.spark.sql.catalyst.parser \
    -lib "$antlr_src" -o "$antlr_out" "$antlr_src/SqlBaseLexer.g4"
antlr_token_dir=$(dirname "$(find "$antlr_out" -type f -name SqlBaseLexer.tokens | head -n 1)")
java -cp "$antlr_cp" org.antlr.v4.Tool \
    -visitor -package org.apache.spark.sql.catalyst.parser \
    -lib "$antlr_token_dir" -o "$antlr_out" "$antlr_src/SqlBaseParser.g4"
find "$antlr_out" -type f -name '*.java' -exec cp -p '{}' "$antlr_java/" ';'
python3 - <<'PYEOF'
# Snappy compression is omitted because the upstream snappy-java source archive
# depends on a missing native-source submodule. LZ4 remains the fallback codec.
p = 'core/src/main/scala/org/apache/spark/io/CompressionCodec.scala'
s = open(p).read()
s = s.replace('import org.xerial.snappy.{Snappy, SnappyInputStream, SnappyOutputStream}\n', '')
s = s.replace('(codec.isInstanceOf[SnappyCompressionCodec] || codec.isInstanceOf[LZFCompressionCodec]\n      || codec.isInstanceOf[LZ4CompressionCodec] || codec.isInstanceOf[ZStdCompressionCodec])',
              '(codec.isInstanceOf[LZFCompressionCodec] || codec.isInstanceOf[LZ4CompressionCodec]\n      || codec.isInstanceOf[ZStdCompressionCodec])')
s = s.replace('    SNAPPY -> classOf[SnappyCompressionCodec].getName,\n', '')
s = s.replace('val FALLBACK_COMPRESSION_CODEC = SNAPPY', 'val FALLBACK_COMPRESSION_CODEC = LZ4')
start = s.index('/**\n * :: DeveloperApi ::\n * Snappy implementation')
end = s.index('/**\n * :: DeveloperApi ::\n * ZStandard implementation')
s = s[:start] + s[end:]
open(p, 'w').write(s)
PYEOF
python3 - <<'PYEOF'
# Make the JAX-RS API explicit. The reduced offline Maven metadata does not
# always propagate transitive dependencies onto the Scala compiler classpath.
p = 'core/pom.xml'
s = open(p).read()
needle = '''    <dependency>
      <groupId>org.glassfish.jersey.core</groupId>
      <artifactId>jersey-common</artifactId>
    </dependency>
'''
replacement = '''    <dependency>
      <groupId>jakarta.ws.rs</groupId>
      <artifactId>jakarta.ws.rs-api</artifactId>
      <version>3.0.0</version>
    </dependency>
''' + needle
if 'jakarta.ws.rs-api' not in s:
    s = s.replace(needle, replacement)
open(p, 'w').write(s)
PYEOF
python3 - <<'PYEOF'
for p in [
    'core/src/main/scala/org/apache/spark/deploy/SparkCuratorUtil.scala',
    'core/src/main/scala/org/apache/spark/deploy/master/ZooKeeperLeaderElectionAgent.scala',
    'core/src/main/scala/org/apache/spark/deploy/master/ZooKeeperPersistenceEngine.scala',
    'core/src/main/scala/org/apache/spark/deploy/FaultToleranceTest.scala',
]:
    import os
    if os.path.exists(p):
        os.unlink(p)

p = 'core/src/main/scala/org/apache/spark/deploy/master/RecoveryModeFactory.scala'
s = open(p).read()
s = s.replace('new ZooKeeperPersistenceEngine(conf, serializer)',
    'throw new UnsupportedOperationException("ZooKeeper recovery is not available in this build")')
s = s.replace('new ZooKeeperLeaderElectionAgent(master, conf)',
    'throw new UnsupportedOperationException("ZooKeeper recovery is not available in this build")')
open(p, 'w').write(s)
PYEOF
python3 - <<'PYEOF'
import re
p = 'pom.xml'
s = open(p).read()
s = s.replace('<protobuf.version>4.33.0</protobuf.version>', '<protobuf.version>3.25.5</protobuf.version>')
s = s.replace('<lz4.version>1.8.0</lz4.version>', '<lz4.version>1.10.4</lz4.version>')
s = s.replace('<scala-xml.version>2.4.0</scala-xml.version>', '<scala-xml.version>2.5.0</scala-xml.version>')
s = s.replace('<avro.version>1.12.1</avro.version>', '<avro.version>1.11.4</avro.version>')
open(p, 'w').write(s)

p = 'core/pom.xml'
s = open(p).read()
plugin = '''<plugin>
            <groupId>org.xolstice.maven.plugins</groupId>
            <artifactId>protobuf-maven-plugin</artifactId>
            <version>0.6.1</version>
            <configuration>
              <protocExecutable>%{_libexecdir}/protobuf25/protoc</protocExecutable>
            </configuration>
            <executions>
              <execution>
                <phase>generate-sources</phase>
                <goals>
                  <goal>compile</goal>
                </goals>
              </execution>
            </executions>
          </plugin>'''
pattern = re.compile(r'(?ms)^\s*<plugin>\s*<groupId>com\.github\.os72</groupId>\s*<artifactId>protoc-jar-maven-plugin</artifactId>.*?</plugin>')
s, count = pattern.subn('', s)
if count < 1:
    raise SystemExit('protoc-jar-maven-plugin block not found')
open(p, 'w').write(s)
PYEOF
%{_libexecdir}/protobuf25/protoc -Icore/src/main/protobuf --java_out=core/src/main/java core/src/main/protobuf/org/apache/spark/status/protobuf/store_types.proto

python3 - <<'PYSPARKJETTYVERSION'
# Pin module-level Jetty dependencies explicitly. Both Jetty 9 (required by
# Hadoop daemons) and Jetty 11 (required by Spark) exist in the offline
# repository, so versionless inherited resolution can select the wrong one.
import pathlib, re
for path in pathlib.Path('.').rglob('pom.xml'):
    s = path.read_text()
    def pin(match):
        body = match.group(0)
        if '<version>' in body or '<exclusions>' in body and '</dependency>' not in body:
            return body
        return body.replace('</artifactId>', '</artifactId>\n      <version>11.0.26</version>', 1)
    s2 = re.sub(r'(?ms)\s*<dependency>\s*<groupId>org\.eclipse\.jetty</groupId>\s*<artifactId>jetty-[^<]+</artifactId>.*?</dependency>', pin, s)
    if s2 != s:
        path.write_text(s2)

# Hadoop's shaded client metadata still exposes a partial Jetty 9 transitive
# closure in this repository. Spark must use one consistent Jetty 11 stack, so
# exclude all Jetty artifacts coming through hadoop-client-api/runtime.
jetty_exclusion = '        <exclusion>\n          <groupId>org.eclipse.jetty</groupId>\n          <artifactId>*</artifactId>\n        </exclusion>\n'
excluded = 0
for path in pathlib.Path('.').rglob('pom.xml'):
    s = path.read_text()
    changed = False
    def add_jetty_exclusion(match):
        global excluded, changed
        body = match.group(0)
        if 'org.eclipse.jetty' in body:
            return body
        changed = True
        excluded += 1
        if '<exclusions>' in body:
            return body.replace('</exclusions>', jetty_exclusion + '      </exclusions>', 1)
        nl = chr(10)
        return body.replace('</dependency>', '    <exclusions>' + nl + jetty_exclusion + '    </exclusions>' + nl + '  </dependency>', 1)
    s2 = re.sub(r'(?ms)\s*<dependency>\s*<groupId>org\.apache\.hadoop</groupId>\s*<artifactId>hadoop-client-(?:api|runtime)</artifactId>.*?</dependency>', add_jetty_exclusion, s)
    if changed:
        path.write_text(s2)
if excluded < 2:
    raise SystemExit('hadoop client jetty exclusions not inserted')

# Jetty's own POMs have transitive dependencies on modules that upstream Spark
# does not manage directly. Pin those modules explicitly as Jetty 11 so XMvn
# cannot mediate part of the stack to Jetty 9.
root = pathlib.Path('pom.xml')
s = root.read_text()
missing = [a for a in ('jetty-io', 'jetty-alpn-client', 'jetty-jmx', 'jetty-util-ajax') if '<artifactId>' + a + '</artifactId>' not in s]
if missing:
    entries = ''.join('      <dependency><groupId>org.eclipse.jetty</groupId><artifactId>' + a + '</artifactId><version>${jetty.version}</version></dependency>\n' for a in missing)
    m = re.search(r'(?s)<dependencyManagement>.*?\n(\s*)</dependencies>\s*</dependencyManagement>', s)
    if not m:
        raise SystemExit('dependencyManagement dependencies end not found')
    needle = m.group(1) + '</dependencies>'
    pos = s.find(needle, m.start())
    if pos < 0:
        raise SystemExit('dependencyManagement insertion point not found')
    s = s[:pos] + entries + s[pos:]
    root.write_text(s)
PYSPARKJETTYVERSION

%build
export JAVA_HOME=%{java_home}
%mvn_build -j -f -- -Dscala.version=2.13.18 -Pyarn,hadoop-provided -Dremoteresources.skip=true

%install
%mvn_install

distribution=.
install -d %{buildroot}%{spark_home} %{buildroot}%{_sysconfdir}/spark %{buildroot}%{_bindir}
cp -a "$distribution/bin" "$distribution/sbin" %{buildroot}%{spark_home}/
cp -a assembly/target/scala-2.13/jars "%{buildroot}%{spark_home}/"
cp -a "$distribution/conf/." %{buildroot}%{_sysconfdir}/spark/
ln -rs %{buildroot}%{_sysconfdir}/spark %{buildroot}%{spark_home}/conf
find %{buildroot}%{spark_home} %{buildroot}%{_sysconfdir}/spark \
    -type f -name '*.cmd' -delete
%mvn_subst %{buildroot}%{spark_home}/jars

for command in spark-shell spark-sql spark-submit spark-class; do
    cat > "%{buildroot}%{_bindir}/$command" <<SCRIPT
#!/bin/sh
export JAVA_HOME=\${JAVA_HOME:-%{java_home}}
if command -v hadoop >/dev/null 2>&1; then
    export SPARK_DIST_CLASSPATH="\${SPARK_DIST_CLASSPATH:-\$(hadoop classpath)}"
else
    export SPARK_DIST_CLASSPATH="\${SPARK_DIST_CLASSPATH:-/usr/share/java/hadoop-client-libs/*:/usr/share/java/slf4j2/*}"
fi
exec %{spark_home}/bin/$command "\$@"
SCRIPT
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done

%check
export JAVA_HOME=%{java_home}
hadoop_cp="/usr/share/java/hadoop-client-libs/*:/usr/share/java/slf4j2/*"
if ! SPARK_DIST_CLASSPATH="$hadoop_cp" SPARK_JARS_DIR="$PWD/assembly/target/scala-2.13/jars" bin/spark-submit --version > spark-version.txt 2>&1; then
    cat spark-version.txt
    exit 1
fi
cat spark-version.txt
grep -F "version %{version}" spark-version.txt

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE licenses/
%config(noreplace) %{_sysconfdir}/spark/
%{_bindir}/spark-shell
%{_bindir}/spark-sql
%{_bindir}/spark-submit
%{_bindir}/spark-class
%{spark_home}/

%changelog
%autochangelog
