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
Patch2000:      2000-remove-scopt-example-dependency.patch
Patch2001:      2001-reduce-spark-reactor-and-yarn-integration-part1.patch
Patch2002:      2002-reduce-spark-reactor-and-yarn-integration-part2.patch
Patch2003:      2003-reduce-spark-reactor-and-yarn-integration-part3.patch
Patch2004:      2004-reduce-spark-reactor-and-yarn-integration-part4.patch
Patch2005:      2005-remove-scalafmt-plugin.patch
Patch2006:      2006-pin-remote-resources-plugin.patch
Patch2007:      2007-compile-java-after-scala.patch
Patch2008:      2008-omit-snappy-compression.patch
Patch2009:      2009-declare-jaxrs-api.patch
Patch2010:      2010-omit-zookeeper-recovery.patch
Patch2011:      2011-use-system-protobuf-and-dependency-versions.patch
Patch2012:      2012-pin-jetty11-dependencies.patch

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
BuildRequires:  jetty11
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
%autosetup -n spark-%{version} -N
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
%patch -P 2000 -p1
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='exec-maven-plugin']" assembly/pom.xml
%patch -P 2001 -p1
%patch -P 2002 -p1
%patch -P 2003 -p1
%patch -P 2004 -p1

%patch -P 2005 -p1
%pom_remove_plugin -r :cyclonedx-maven-plugin
sed -i \
    -e 's|<artifactId>maven-bundle-plugin</artifactId>|<artifactId>maven-bundle-plugin</artifactId>|' \
    pom.xml
%patch -P 2006 -p1

# The zinc-free Scala compiler analyses but does not emit bytecode for Java
# sources. Run javac once after Scala compilation so mixed Java/Scala modules
# still contain their Java classes.
%patch -P 2007 -p1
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
%patch -P 2008 -p1
%patch -P 2009 -p1
%patch -P 2010 -p1
%patch -P 2011 -p1
%{_libexecdir}/protobuf25/protoc -Icore/src/main/protobuf --java_out=core/src/main/java core/src/main/protobuf/org/apache/spark/status/protobuf/store_types.proto

%patch -P 2012 -p1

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
