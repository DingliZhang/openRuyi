# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hbase_home %{_libexecdir}/hbase
%global java_home %{_libdir}/jvm/java-25-openjdk
%global hadoop_version 3.5.0
%global hbase_thirdparty_version 4.1.14

Name:           hbase
Version:        2.6.7
Release:        %autorelease
Summary:        Distributed column-family data store
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://hbase.apache.org/
VCS:            git:https://github.com/apache/hbase.git
#!RemoteAsset:  sha256:c452b472439cc254925e42876b510d942af2fdcbf925c70eec9e1506d2c77374
Source0:        https://downloads.apache.org/hbase/%{version}/hbase-%{version}-src.tar.gz
Source1:        hbase-launcher
BuildArch:      noarch
BuildSystem:    maven
# Compile test fixtures required by the shaded testing utility and consumers.
BuildOption(build):  -j -G assembly:single -- -Dhadoop.profile=3.0 -Dhadoop-three.version=%{hadoop_version} -DskipTests -Dos.detected.classifier=linux-%{_arch} -pl :hbase-assembly,:hbase-shaded-testing-util -am

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  protobuf2-compiler
BuildRequires:  protobuf34-compiler
BuildRequires:  mvn(at.yawk.lz4:lz4-java)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(com.lmax:disruptor)
BuildRequires:  mvn(com.sun.activation:javax.activation)
BuildRequires:  mvn(com.sun.xml.ws:jaxws-rt)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core:3.2.6)
BuildRequires:  mvn(io.opentelemetry.semconv:opentelemetry-semconv)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(javax.activation:javax.activation-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.servlet.jsp:javax.servlet.jsp-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(net.revelc.code:warbucks-maven-plugin)
BuildRequires:  mvn(org.agrona:agrona)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.apache.avro:avro:1.11.5)
BuildRequires:  mvn(org.apache.commons:commons-crypto)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.curator:curator-client)
BuildRequires:  mvn(org.apache.curator:curator-framework)
BuildRequires:  mvn(org.apache.curator:curator-recipes)
BuildRequires:  mvn(org.apache.hadoop:hadoop-annotations:%{hadoop_version})
BuildRequires:  mvn(org.apache.hadoop:hadoop-auth:%{hadoop_version})
BuildRequires:  mvn(org.apache.hadoop:hadoop-client:%{hadoop_version})
BuildRequires:  mvn(org.apache.hadoop:hadoop-common:%{hadoop_version})
BuildRequires:  mvn(org.apache.hadoop:hadoop-common::tests:%{hadoop_version})
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs:%{hadoop_version})
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs::tests:%{hadoop_version})
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs-client:%{hadoop_version})
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core:%{hadoop_version})
BuildRequires:  mvn(org.apache.hadoop:hadoop-minicluster:%{hadoop_version})
BuildRequires:  mvn(org.apache.hadoop:hadoop-minikdc:%{hadoop_version})
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-gson:%{hbase_thirdparty_version})
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-jackson-jaxrs-json-provider:%{hbase_thirdparty_version})
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-jersey:%{hbase_thirdparty_version})
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-jetty:%{hbase_thirdparty_version})
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-miscellaneous:%{hbase_thirdparty_version})
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-netty:%{hbase_thirdparty_version})
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-netty-tcnative:%{hbase_thirdparty_version})
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-protobuf:%{hbase_thirdparty_version})
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-thrift:%{hbase_thirdparty_version})
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-unsafe:%{hbase_thirdparty_version})
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j-impl)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.tomcat:tomcat-jasper)
BuildRequires:  mvn(org.apache.yetus:audience-annotations)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.jruby.jcodings:jcodings)
BuildRequires:  mvn(org.jruby.joni:joni)
BuildRequires:  mvn(org.jruby:jruby-complete) = 9.3.15.0
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.13.4)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j)
BuildRequires:  mvn(org.slf4j:jul-to-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)

Requires:       java-25-openjdk-headless

%description
Apache HBase provides random, real-time read and write access to large
datasets. It supports a standalone mode as well as distributed operation
on the Hadoop Distributed File System.

%package        shaded-client
Summary:        Shaded Apache HBase Java client libraries

%description    shaded-client
The Apache HBase client and the client built for applications that supply
their own Hadoop libraries.

%prep
%autosetup -n hbase-%{version}

# The RPM build runs the upstream code generators and binary assembly.
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin -r :maven-checkstyle-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-site-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :spotbugs-maven-plugin
%pom_remove_plugin -r :spotless-maven-plugin

# Use the installed compilers for both protobuf API generations.
%pom_xpath_remove "pom:build/pom:extensions/pom:extension[pom:artifactId='os-maven-plugin']"
%pom_xpath_replace "pom:plugin[pom:artifactId='protobuf-maven-plugin']//pom:protocArtifact" \
    '<protocExecutable>%{_libexecdir}/protobuf2/protoc</protocExecutable>'
%pom_xpath_replace "pom:plugin[pom:artifactId='protobuf-maven-plugin']//pom:protocArtifact" \
    '<protocExecutable>%{_libexecdir}/protobuf34/protoc</protocExecutable>' hbase-protocol-shaded

%build -p
export JAVA_HOME=%{java_home}
%mvn_compat_version 'org.apache.hbase:*' %{version}
%mvn_package :hbase-shaded-client shaded-client
%mvn_package :hbase-shaded-client-byo-hadoop shaded-client

%install -a
install -d target/hbase-distribution %{buildroot}%{hbase_home} \
    %{buildroot}%{_sysconfdir}/hbase %{buildroot}%{_bindir}
tar -xf hbase-assembly/target/hbase-%{version}-bin.tar.gz --strip-components=1 -C target/hbase-distribution
cp -a target/hbase-distribution/{bin,lib} %{buildroot}%{hbase_home}/
cp -a target/hbase-distribution/conf/. %{buildroot}%{_sysconfdir}/hbase/
ln -rs %{buildroot}%{_sysconfdir}/hbase %{buildroot}%{hbase_home}/conf
find %{buildroot}%{hbase_home} %{buildroot}%{_sysconfdir}/hbase \
    -type f -name '*.cmd' -delete
%mvn_subst %{buildroot}%{hbase_home}/lib

sed -e 's|@JAVA_HOME@|%{java_home}|g' -e 's|@HBASE_HOME@|%{hbase_home}|g' \
    %{SOURCE1} > hbase-launcher
install -m 0755 hbase-launcher %{buildroot}%{_bindir}/hbase

%check
export JAVA_HOME=%{java_home}
export HBASE_DISABLE_HADOOP_CLASSPATH_LOOKUP=true
"$PWD/target/hbase-distribution/bin/hbase" version > hbase-version.txt
grep -F 'HBase %{version}' hbase-version.txt
jar tf hbase-shell/target/hbase-shell-%{version}.jar | grep -Fx 'shell.rb'
jar tf hbase-shaded/hbase-shaded-client-byo-hadoop/target/hbase-shaded-client-byo-hadoop-%{version}.jar | \
    grep -Fx 'org/apache/hadoop/hbase/client/ConnectionFactory.class'

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt
%config(noreplace) %{_sysconfdir}/hbase/
%{_bindir}/hbase
%{hbase_home}/

%files shaded-client -f .mfiles-shaded-client
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
