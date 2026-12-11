# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hadoop_home     %{_libexecdir}/hadoop
%global java_home       %{_libdir}/jvm/java-25-openjdk
%global protobuf_home   %{_libdir}/protobuf25
%global jetty_version   9.4.58.v20250814
%global jersey_version  2.46
%global avro_version    1.11.5
%global thirdparty_version 1.5.0
%global hbase_version   2.6.7
%global flavor          @BUILD_FLAVOR@%{nil}

Name:           hadoop
Version:        3.5.0
Release:        %autorelease
Summary:        Distributed storage and data processing framework
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND MIT
URL:            https://hadoop.apache.org/
VCS:            git:https://github.com/apache/hadoop.git
#!RemoteAsset:  sha256:45328a7e5a8fb29ca8503f33e5f0269f8fbbce8824ec9127426aad6d1d9af023
Source0:        https://downloads.apache.org/hadoop/common/hadoop-%{version}/hadoop-%{version}-src.tar.gz
Source1:        hadoop-launcher
# Downstream: use the packaged GoogleTest for the offline libhdfspp build.
Patch0:         2000-use-system-googletest.patch
# Downstream: embed the RPM source timestamp in Hadoop's version information.
Patch1:         2001-honor-source-date-epoch.patch

BuildSystem:    maven
%if "%{flavor}" == "timeline-hbase"
BuildArch:      noarch
BuildOption(build):  -j -- -DskipTests -pl :hadoop-yarn-server-timelineservice-hbase,:hadoop-yarn-server-timelineservice-hbase-common,:hadoop-yarn-server-timelineservice-hbase-client,:hadoop-yarn-server-timelineservice-hbase-server,:hadoop-yarn-server-timelineservice-hbase-server-2,:hadoop-yarn-server-timelineservice-hbase-tests

BuildRequires:  hadoop = %{version}
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.hbase:hbase-client:%{hbase_version})
BuildRequires:  mvn(org.apache.hbase:hbase-common:%{hbase_version})
BuildRequires:  mvn(org.apache.hbase:hbase-server:%{hbase_version})
BuildRequires:  mvn(org.apache.hbase:hbase-server::tests:%{hbase_version})
BuildRequires:  mvn(org.apache.hbase:hbase-shaded-client-byo-hadoop:%{hbase_version})
BuildRequires:  mvn(org.apache.hbase:hbase-testing-util:%{hbase_version})
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
%else
# Compile and package the upstream test fixtures used by downstream projects.
BuildOption(build):  -j -- -Pdist,native,non-x86_64,!x86_64 -Dtar -DskipTests -Dprotobuf.compiler.version=PATH -Drequire.openssl -Drequire.snappy -Drequire.zstd -Dos.detected.classifier=linux-%{_arch}

BuildRequires:  boost-devel
BuildRequires:  cmake
BuildRequires:  cyrus-sasl-devel
BuildRequires:  gcc-c++
BuildRequires:  gtest-devel
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  make
BuildRequires:  protobuf25-devel
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(snappy)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  mvn(at.yawk.lz4:lz4-java)
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-base)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-jaxb-annotations)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.inject.extensions:guice-servlet)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(com.jcraft:jsch)
BuildRequires:  mvn(com.microsoft.sqlserver:mssql-jdbc)
BuildRequires:  mvn(com.nimbusds:nimbus-jose-jwt)
BuildRequires:  mvn(com.zaxxer:HikariCP)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-daemon:commons-daemon)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(commons-net:commons-net)
BuildRequires:  mvn(dnsjava:dnsjava)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.netty:netty-all:4.1.130.Final)
BuildRequires:  mvn(io.netty:netty-handler:4.1.130.Final)
BuildRequires:  mvn(io.netty:netty-transport-native-epoll::linux-%{_arch}:4.1.130.Final)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.json:jakarta.json-api)
BuildRequires:  mvn(jakarta.servlet.jsp:jakarta.servlet.jsp-api)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api) = 4.0.4
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api) = 2.1.6
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api) = 2.3.3
BuildRequires:  mvn(javax.cache:cache-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(net.jodah:failsafe)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.avro:avro:%{avro_version})
BuildRequires:  mvn(org.apache.avro:avro-maven-plugin:%{avro_version})
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-configuration2)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.curator:curator-client)
BuildRequires:  mvn(org.apache.curator:curator-framework)
BuildRequires:  mvn(org.apache.curator:curator-recipes)
BuildRequires:  mvn(org.apache.curator:curator-test)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-guava:%{thirdparty_version})
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-protobuf_3_25:%{thirdparty_version})
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.kerby:kerb-core)
BuildRequires:  mvn(org.apache.kerby:kerb-simplekdc)
BuildRequires:  mvn(org.apache.kerby:kerb-util)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-war-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper::tests:)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.eclipse.jetty.websocket:javax-websocket-server-impl) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty.websocket:websocket-client) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-server) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-util) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-util-ajax) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-webapp) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.persistence:org.eclipse.persistence.moxy)
BuildRequires:  mvn(org.ehcache:ehcache)
BuildRequires:  mvn(org.fusesource.leveldbjni:leveldbjni-all)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet) = %{jersey_version}
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet-core) = %{jersey_version}
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-client) = %{jersey_version}
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-common) = %{jersey_version}
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-server) = %{jersey_version}
BuildRequires:  mvn(org.glassfish.jersey.inject:jersey-hk2) = %{jersey_version}
BuildRequires:  mvn(org.glassfish:javax.json)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.hsqldb:hsqldb::jdk8:)
BuildRequires:  mvn(org.jsonschema2pojo:jsonschema2pojo-core)
BuildRequires:  mvn(org.jsonschema2pojo:jsonschema2pojo-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.mockito:mockito-inline)
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-reload4j)
BuildRequires:  mvn(org.wildfly.openssl:wildfly-openssl-java)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)

Requires:       java-25-openjdk-headless
%endif

%description
Apache Hadoop provides the Hadoop Distributed File System, the YARN resource
manager, and MapReduce. This package contains the services, command-line tools,
and native libraries.

%if "%{flavor}" == "timeline-hbase"
%package        timeline-hbase
Summary:        HBase storage for the YARN Timeline Service
Requires:       %{name} = %{version}

%description    timeline-hbase
HBase client and server integrations and coprocessor artifacts for the YARN
Timeline Service.
%else

%package        client-libs
Summary:        Shaded Apache Hadoop Java client API and runtime
Requires:       mvn(ch.qos.reload4j:reload4j)
Requires:       mvn(commons-logging:commons-logging)
Requires:       mvn(org.slf4j:slf4j-api)

%description    client-libs
The Hadoop client API and runtime JARs built by the upstream Hadoop reactor.
The shaded runtime isolates implementation dependencies from client applications.

%package        client-minicluster
Summary:        Shaded Apache Hadoop client test cluster
Requires:       %{name}-client-libs = %{version}-%{release}

%description    client-minicluster
The Apache Hadoop client MiniCluster for integration tests against the shaded
client API and runtime.
%endif

%prep
%autosetup -n hadoop-%{version}-src -p1

%if "%{flavor}" == "timeline-hbase"
# The HBase adapter builds against released Hadoop and HBase RPMs.
%pom_xpath_set pom:properties/pom:hbase.version %{hbase_version} hadoop-project
%else
# Optional cloud connectors and the HBase timeline storage use their own
# dependency sets. The main reactor keeps the HDFS and YARN servers and clients.
%pom_disable_module hadoop-cloud-storage-project
for module in hadoop-aliyun hadoop-aws hadoop-azure hadoop-azure-datalake hadoop-kafka hadoop-openstack; do
    %pom_disable_module "$module" hadoop-tools
    %pom_remove_dep org.apache.hadoop:"$module" hadoop-tools/hadoop-tools-dist
done

yarn_dir=hadoop-yarn-project/hadoop-yarn
server_dir="$yarn_dir/hadoop-yarn-server"
for module in hadoop-yarn-server-timelineservice-hbase hadoop-yarn-server-timelineservice-hbase-tests hadoop-yarn-server-timelineservice-documentstore; do
    %pom_disable_module "$module" "$server_dir"
done
for artifact in hadoop-yarn-server-timelineservice-hbase-client hadoop-yarn-server-timelineservice-hbase-tests hadoop-yarn-server-timelineservice-hbase-server-2 hadoop-yarn-server-timelineservice-documentstore; do
    %pom_remove_dep org.apache.hadoop:"$artifact" hadoop-yarn-project
done

# The CSI module uses a separate gRPC code generator and native closure.
%pom_disable_module hadoop-yarn-csi "$yarn_dir"
%pom_remove_dep org.apache.hadoop:hadoop-yarn-csi hadoop-yarn-project
%endif

# POMs for the optional JavaScript UIs are retained. Their npm profiles are
# inactive in the RPM build.
%pom_remove_plugin -r :maven-checkstyle-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-site-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :license-maven-plugin
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin -r :dependency-check-maven

# Use the installed compiler and apply the same platform classifier to Netty.
%pom_xpath_remove "pom:build/pom:extensions/pom:extension[pom:artifactId='os-maven-plugin']" hadoop-project
%pom_xpath_replace "pom:plugin[pom:groupId='org.xolstice.maven.plugins']/pom:configuration/pom:protocArtifact" \
    '<protocExecutable>${protoc.path}</protocExecutable>' hadoop-project

%build -p
%mvn_compat_version 'org.apache.hadoop:*' %{version}
%if "%{flavor}" == "timeline-hbase"
%mvn_package ':hadoop-yarn-server-timelineservice-hbase*' timeline-hbase

%check
timeline=hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server/hadoop-yarn-server-timelineservice-hbase
test -s "$timeline/hadoop-yarn-server-timelineservice-hbase-client/target/hadoop-yarn-server-timelineservice-hbase-client-%{version}.jar"
test -s "$timeline/hadoop-yarn-server-timelineservice-hbase-server/hadoop-yarn-server-timelineservice-hbase-server-2/target/hadoop-yarn-server-timelineservice-hbase-server-2-%{version}.jar"

%files timeline-hbase -f .mfiles-timeline-hbase
%doc README.txt
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/
%else
%set_build_flags
export JAVA_HOME=%{java_home}
export PROTOBUF_HOME=%{protobuf_home}
export HADOOP_PROTOC_PATH=%{_libexecdir}/protobuf25/protoc
export PATH=%{protobuf_home}/bin:$PATH
export CMAKE_POLICY_VERSION_MINIMUM=3.5

%mvn_package :hadoop-client-api client-libs
%mvn_package :hadoop-client-runtime client-libs
%mvn_package :hadoop-client-minicluster client-minicluster

%install -a
distribution=hadoop-dist/target/hadoop-%{version}
install -d %{buildroot}%{hadoop_home}/etc %{buildroot}%{_bindir} \
    %{buildroot}%{_sysconfdir}/hadoop
cp -a "$distribution"/{bin,include,lib,libexec,sbin,share} %{buildroot}%{hadoop_home}/
cp -a "$distribution/etc/hadoop/." %{buildroot}%{_sysconfdir}/hadoop/
ln -rs %{buildroot}%{_sysconfdir}/hadoop %{buildroot}%{hadoop_home}/etc/hadoop

find %{buildroot}%{hadoop_home} %{buildroot}%{_sysconfdir}/hadoop \
    -type f -name '*.cmd' -delete
# The upstream client bundle is installed through XMvn into its own subpackage.
if test -d %{buildroot}%{hadoop_home}/share/hadoop/client; then
    find %{buildroot}%{hadoop_home}/share/hadoop/client -type f -name '*.jar' -delete
fi
%mvn_subst %{buildroot}%{hadoop_home}/share/hadoop

sed -e 's|@JAVA_HOME@|%{java_home}|g' -e 's|@HADOOP_HOME@|%{hadoop_home}|g' \
    %{SOURCE1} > hadoop-launcher
for command in hadoop hdfs mapred yarn; do
    install -m 0755 hadoop-launcher "%{buildroot}%{_bindir}/$command"
done

%check
export JAVA_HOME=%{java_home}
distribution="$PWD/hadoop-dist/target/hadoop-%{version}"
"$distribution/bin/hadoop" version > hadoop-version.txt
grep -Fx 'Hadoop %{version}' hadoop-version.txt
test -s "$distribution/lib/native/libhadoop.so"
test -s "$distribution/share/hadoop/yarn/hadoop-yarn-server-resourcemanager-%{version}.jar"
test -s "$distribution/share/hadoop/hdfs/hadoop-hdfs-%{version}.jar"
test -s "$distribution/share/hadoop/mapreduce/hadoop-mapreduce-client-jobclient-%{version}.jar"
jar tf hadoop-client-modules/hadoop-client-api/target/hadoop-client-api-%{version}.jar | \
    grep -Fx 'org/apache/hadoop/fs/FSDataInputStream.class'

%files -f .mfiles
%doc README.txt
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/
%config(noreplace) %{_sysconfdir}/hadoop/
%{_bindir}/hadoop
%{_bindir}/hdfs
%{_bindir}/mapred
%{_bindir}/yarn
%{hadoop_home}/

%files client-libs -f .mfiles-client-libs
%license LICENSE-binary NOTICE-binary licenses-binary/

%files client-minicluster -f .mfiles-client-minicluster
%license LICENSE-binary NOTICE-binary licenses-binary/
%endif

%changelog
%autochangelog
