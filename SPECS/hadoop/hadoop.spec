# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hadoop_home   %{_libexecdir}/hadoop
%global java_home     %{_libdir}/jvm/java-25-openjdk
%global protobuf_home %{_libdir}/protobuf25

%global __provides_exclude_from ^%{hadoop_home}/lib/native/
%global __requires_exclude ^lib(jvm|hadoop|hdfs|hdfspp|nativetask)\\.so.*$

Name:           hadoop
Version:        3.5.0
Release:        %autorelease
Summary:        Distributed storage and data processing framework
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND MIT
URL:            https://hadoop.apache.org/
VCS:            git:https://github.com/apache/hadoop.git
#!RemoteAsset:  sha256:45328a7e5a8fb29ca8503f33e5f0269f8fbbce8824ec9127426aad6d1d9af023
Source0:        https://downloads.apache.org/hadoop/common/hadoop-%{version}/hadoop-%{version}-src.tar.gz

# Downstream: use the packaged GoogleTest for the offline libhdfspp build.
Patch2000:      2000-use-system-googletest.patch
# Downstream: exclude test fixtures from the distribution assemblies.
Patch2001:      2001-skip-test-fixtures-in-assemblies.patch
Patch2002:      2002-make-version-info-reproducible.patch
Patch2003:      2003-trim-dist-layout.patch
Patch2004:      2004-trim-yarn-aggregate-dependencies.patch
Patch2005:      2005-use-spotbugs-annotations-in-hdfs.patch
Patch2006:      2006-remove-moxy-mapreduce-integration.patch
Patch2007:      2007-remove-test-dependencies-and-client-checks.patch
Patch2008:      2008-adapt-security-optional-backends.patch
Patch2009:      2009-trim-client-server-optional-integrations.patch
Patch2010:      2010-disable-zookeeper-signer-provider.patch
Patch2011:      2011-build-native-client-library-only.patch
Patch2012:      2012-omit-cloud-native-and-hbase-modules.patch
Patch2013:      2013-trim-federation-registry-and-nodemanager-integrations-part1.patch
Patch2014:      2014-trim-federation-registry-and-nodemanager-integrations-part2.patch
Patch2015:      2015-remove-native-test-executions.patch
Patch2016:      2016-accept-native-test-results.patch

BuildRequires:  boost-devel
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  grpc-java-protoc-plugin
BuildRequires:  gtest-devel
BuildRequires:  java-25-openjdk
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  protobuf25-devel
BuildRequires:  python3
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(snappy)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  cyrus-sasl-devel
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.avro:avro-maven-plugin:1.11.4)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-guava)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-protobuf_3_25)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-war-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)

BuildRequires:  mvn(org.apache.commons:commons-configuration2)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-jaxb-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider)
BuildRequires:  mvn(com.google.inject.extensions:guice-servlet)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(net.jodah:failsafe)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.kerby:kerb-core)
BuildRequires:  mvn(org.apache.kerby:kerb-util)
BuildRequires:  mvn(at.yawk.lz4:lz4-java)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util-ajax) = 9.4.58.v20250814
BuildRequires:  mvn(commons-daemon:commons-daemon) = 1.0.13
BuildRequires:  mvn(org.fusesource.leveldbjni:leveldbjni-all) = 1.8
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations) = 4.9.3
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-common) = 2.46
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-client) = 2.46
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-server) = 2.46
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet) = 2.46
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet-core) = 2.46
BuildRequires:  mvn(org.eclipse.jetty:jetty-server) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-util) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-webapp) = 9.4.58.v20250814
BuildRequires:  mvn(io.netty:netty-handler) = 4.2.7.Final
BuildRequires:  mvn(io.netty:netty-all) = 4.2.7.Final
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(com.jcraft:jsch)
BuildRequires:  mvn(commons-net:commons-net)
BuildRequires:  mvn(jakarta.servlet.jsp:jakarta.servlet.jsp-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api) = 2.3.3
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api) = 2.1.6
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api) = 4.0.4
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
Requires:       java-25-openjdk-headless

%description
Apache Hadoop provides the Hadoop Distributed File System (HDFS), the YARN
resource manager, and the MapReduce processing framework. It includes command
line clients and the native compression and filesystem libraries.

%prep
%autosetup -n hadoop-%{version}-src -p1 -N
%patch -P 2000 -p1
%patch -P 2001 -p1
%patch -P 2002 -p1
%pom_remove_plugin -r :maven-bundle-plugin
%pom_disable_module hadoop-minicluster
%pom_disable_module hadoop-client-modules
%pom_disable_module hadoop-auth-examples hadoop-common-project
%pom_remove_dep org.apache.hadoop:hadoop-hdfs-native-client hadoop-dist/pom.xml
%patch -P 2003 -p1
%pom_disable_module hadoop-dynamometer hadoop-tools
%pom_disable_module hadoop-archive-logs hadoop-tools
%pom_disable_module hadoop-resourceestimator hadoop-tools
%pom_disable_module hadoop-sls hadoop-tools
%pom_disable_module hadoop-fs2img hadoop-tools
%pom_disable_module hadoop-openstack hadoop-tools
%pom_disable_module hadoop-azure hadoop-tools
%pom_disable_module hadoop-aws hadoop-tools
%pom_disable_module hadoop-kafka hadoop-tools
%pom_disable_module hadoop-azure-datalake hadoop-tools
%pom_disable_module hadoop-aliyun hadoop-tools
%pom_disable_module hadoop-benchmark hadoop-tools
%pom_disable_module hadoop-compat-bench hadoop-tools
%pom_disable_module hadoop-pipes hadoop-tools
%pom_disable_module hadoop-yarn-applications-distributedshell hadoop-yarn-project/hadoop-yarn/hadoop-yarn-applications
%pom_disable_module hadoop-yarn-services hadoop-yarn-project/hadoop-yarn/hadoop-yarn-applications
%pom_disable_module hadoop-yarn-applications-catalog hadoop-yarn-project/hadoop-yarn/hadoop-yarn-applications
%pom_disable_module hadoop-yarn-applications-mawo hadoop-yarn-project/hadoop-yarn/hadoop-yarn-applications
%pom_remove_dep org.hsqldb:hsqldb hadoop-mapreduce-project/hadoop-mapreduce-examples/pom.xml
rm -f hadoop-mapreduce-project/hadoop-mapreduce-examples/src/main/java/org/apache/hadoop/examples/DBCountPageView.java
sed -i '/pgd.addClass("dbcount", DBCountPageView.class/d' hadoop-mapreduce-project/hadoop-mapreduce-examples/src/main/java/org/apache/hadoop/examples/ExampleDriver.java
%patch -P 2004 -p1
%pom_disable_module hadoop-hdfs-rbf hadoop-hdfs-project
%pom_disable_module hadoop-yarn-server-applicationhistoryservice hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server
%pom_disable_module hadoop-yarn-server-timeline-pluginstorage hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server
%pom_disable_module hadoop-yarn-server-timelineservice hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server
%pom_disable_module hadoop-yarn-server-timelineservice-hbase hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server
%pom_disable_module hadoop-yarn-server-timelineservice-hbase-tests hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server
%pom_disable_module hadoop-yarn-server-resourcemanager hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server
%pom_disable_module hadoop-yarn-server-sharedcachemanager hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server
%pom_disable_module hadoop-yarn-server-tests hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server
%pom_disable_module hadoop-yarn-server-router hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server
%pom_disable_module hadoop-yarn-server-timelineservice-documentstore hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server
%pom_disable_module hadoop-yarn-server-globalpolicygenerator hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server
%pom_remove_plugin -r :maven-site-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :license-maven-plugin
%pom_remove_plugin -r :jsonschema2pojo-maven-plugin
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :phantomjs-maven-plugin
%pom_remove_plugin -r :jasmine-maven-plugin
%pom_remove_plugin -r :frontend-maven-plugin
%pom_remove_plugin -r :yuicompressor-maven-plugin
%pom_xpath_set pom:properties/pom:maven-remote-resources-plugin.version 3.1.0
%pom_xpath_set pom:properties/pom:avro.version 1.11.4 hadoop-project/pom.xml
%patch -P 2005 -p1
cp -a hadoop-common-project/hadoop-common/src/main/proto2-generated/. hadoop-common-project/hadoop-common/src/main/java/
%patch -P 2006 -p1
sed -i -e 's|<reload4j.version>1.2.22</reload4j.version>|<reload4j.version>1.2.25</reload4j.version>|' -e 's|<metrics.version>3.2.4</metrics.version>|<metrics.version>4.2.37</metrics.version>|' hadoop-project/pom.xml
%pom_remove_plugin -r :directory-maven-plugin
%pom_remove_plugin -r :build-helper-maven-plugin
%pom_remove_dep -r io.github.zhtttylz:jdiff
%pom_remove_dep -r org.apache.hadoop:hadoop-minikdc
%pom_remove_dep -r org.apache.hadoop:hadoop-minicluster
%pom_remove_dep -r org.jsonschema2pojo:jsonschema2pojo-core
%pom_remove_dep -r org.xerial.snappy:snappy-java
%pom_remove_dep -r com.nimbusds:nimbus-jose-jwt
%pom_remove_dep -r org.apache.zookeeper:zookeeper
%pom_remove_dep -r org.apache.curator:curator-client
%pom_remove_dep -r org.apache.curator:curator-framework
%pom_remove_dep -r org.apache.curator:curator-recipes
%pom_remove_dep -r org.ehcache:ehcache
%pom_remove_dep -r com.github.ben-manes.caffeine:caffeine
%pom_remove_dep -r com.zaxxer:HikariCP
%pom_remove_dep -r com.microsoft.sqlserver:mssql-jdbc
%pom_remove_dep -r javax.cache:cache-api
%pom_remove_dep -r org.eclipse.persistence:org.eclipse.persistence.moxy
%pom_remove_dep -r net.java.dev.jna:jna
%pom_remove_dep -r org.eclipse.jetty.websocket:javax-websocket-server-impl
%pom_remove_dep -r jakarta.activation:jakarta.activation-api
%pom_remove_dep -r org.glassfish.jaxb:jaxb-runtime
%pom_remove_dep -r org.eclipse.jetty.websocket:websocket-client
%pom_remove_dep -r org.glassfish.jersey.inject:jersey-hk2
%pom_remove_dep -r io.netty:netty-transport-native-epoll
%pom_remove_dep -r dnsjava:dnsjava
%pom_remove_dep -r org.wildfly.openssl:wildfly-openssl
%pom_remove_dep -r org.wildfly.openssl:wildfly-openssl-java
%pom_remove_dep -r org.slf4j:slf4j-reload4j
%patch -P 2007 -p1
rm -f hadoop-common-project/hadoop-auth/src/main/java/org/apache/hadoop/security/authentication/server/JWTRedirectAuthenticationHandler.java
rm -f hadoop-common-project/hadoop-auth/src/main/java/org/apache/hadoop/security/authentication/util/ZKSignerSecretProvider.java
rm -f hadoop-common-project/hadoop-auth/src/main/java/org/apache/hadoop/security/authentication/util/ZookeeperClient.java
%patch -P 2008 -p1
%patch -P 2009 -p1
%patch -P 2010 -p1
rm -rf hadoop-common-project/hadoop-annotations/src/main/java/org/apache/hadoop/classification/tools
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:compilerArgs" hadoop-common-project/hadoop-annotations/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-jar-plugin']" hadoop-common-project/hadoop-auth/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-jar-plugin']" hadoop-project-dist/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-jar-plugin']" hadoop-tools/hadoop-distcp/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-jar-plugin']" hadoop-tools/hadoop-federation-balance/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:extensions/pom:extension[pom:artifactId='os-maven-plugin']" hadoop-project/pom.xml
%patch -P 2011 -p1

# The container-storage-interface plugin and the HBase-backed timeline service
# are optional integrations.  Omitting them also avoids the Hadoop/HBase build
# dependency cycle in the initial offline package closure.
%patch -P 2012 -p1

# Use the system Protobuf 25 compiler for generated Java sources.
%pom_xpath_replace "pom:plugin[pom:groupId='org.xolstice.maven.plugins']/pom:configuration/pom:protocArtifact" \
    '<protocExecutable>${protoc.path}</protocExecutable>' hadoop-project

# SQL/JCache/Caffeine federation backends are optional YARN federation
# integrations. Keep the Guava-backed cache and memory/Zookeeper-less state
# stores in this bootstrap build, and omit their external database/cache
# dependency closure.
%patch -P 2013 -p1
%patch -P 2014 -p1

%patch -P 2015 -p1
%patch -P 2016 -p1

%build
%set_build_flags
export JAVA_HOME=%{java_home}
export PROTOBUF_HOME=%{protobuf_home}
export HADOOP_PROTOC_PATH=%{_libexecdir}/protobuf25/protoc
export PATH=%{protobuf_home}/bin:$PATH
export CMAKE_POLICY_VERSION_MINIMUM=3.5

# Use the legacy Protobuf sources shipped by upstream on both architectures.
%mvn_build -j -f -- -P'dist,native,non-x86_64,!x86_64' -Dtar \
    -Dprotobuf.compiler.version=PATH -Drequire.openssl -Drequire.snappy -Drequire.zstd -Dmaven.compiler.release=17

%install
%mvn_install

distribution=hadoop-dist/target/hadoop-%{version}
install -d %{buildroot}%{hadoop_home}/etc %{buildroot}%{_bindir} \
    %{buildroot}%{_sysconfdir}/hadoop
cp -a "$distribution"/{bin,include,lib,libexec,sbin,share} %{buildroot}%{hadoop_home}/
cp -a "$distribution/etc/hadoop/." %{buildroot}%{_sysconfdir}/hadoop/
ln -rs %{buildroot}%{_sysconfdir}/hadoop %{buildroot}%{hadoop_home}/etc/hadoop

find %{buildroot}%{hadoop_home} %{buildroot}%{_sysconfdir}/hadoop \
    -type f -name '*.cmd' -delete
%mvn_subst %{buildroot}%{hadoop_home}/share/hadoop

for command in hadoop hdfs mapred yarn; do
    cat > "%{buildroot}%{_bindir}/$command" <<SCRIPT
#!/bin/sh
export JAVA_HOME=\${JAVA_HOME:-%{java_home}}
exec %{hadoop_home}/bin/$command "\$@"
SCRIPT
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done

%check
export JAVA_HOME=%{java_home}
distribution="$PWD/hadoop-dist/target/hadoop-%{version}"
"$distribution/bin/hadoop" version > hadoop-version.txt
grep -Fx 'Hadoop %{version}' hadoop-version.txt
test -e "$distribution/lib/native/libhadoop.so"

%files -f .mfiles
%doc README.txt
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/
%config(noreplace) %{_sysconfdir}/hadoop/
%{_bindir}/hadoop
%{_bindir}/hdfs
%{_bindir}/mapred
%{_bindir}/yarn
%{hadoop_home}/

%changelog
%autochangelog
