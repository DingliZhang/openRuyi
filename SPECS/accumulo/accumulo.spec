# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           accumulo
Version:        1.10.4
Release:        %autorelease
Summary:        Apache Accumulo client and tracing libraries
License:        Apache-2.0
URL:            https://accumulo.apache.org/
VCS:            git:https://github.com/apache/accumulo.git
#!RemoteAsset:  sha256:4bb0d9dbe8febd812a7c9c0f907bdafdcf213f71e9935e38d8873e807d02c3fd
Source0:        https://codeload.github.com/apache/accumulo/tar.gz/refs/tags/rel/%{version}#/accumulo-%{version}.tar.gz
# Adapt the Accumulo client to the distribution Thrift Java API.
Patch0:         2000-adapt-thrift-transport-api.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -DskipFormat
BuildOption(build):  -Dhadoop.profile=3
BuildOption(build):  -pl
BuildOption(build):  :accumulo-project,:accumulo-core,:accumulo-start,:accumulo-fate,:accumulo-trace

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  thrift-java-compiler
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.beust:jcommander)
BuildRequires:  mvn(com.google.auto.service:auto-service)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-configuration:commons-configuration)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-vfs2)
BuildRequires:  mvn(org.apache.commons:commons-vfs2-hdfs)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-runtime)
BuildRequires:  mvn(org.apache.htrace:htrace-core)
BuildRequires:  mvn(org.apache.maven.plugins:maven-resources-plugin)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.gaul:modernizer-maven-annotations)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The Accumulo client reads and writes data in distributed, sorted key/value
tables. This package includes the client, tracing API, fault-tolerant
executor and class loader used by applications such as Apache Hive.

%prep
%autosetup -p1 -n accumulo-rel-%{version}

# Generate service interfaces with the compiler matching the Java runtime.
for idl in core/src/main/thrift/*.thrift; do
    %{_libexecdir}/thrift-java/thrift --gen java:generated_annotations=suppress \
        -out core/src/main/java "$idl"
done
sed -i 's/transport.TFramedTransport/transport.layered.TFramedTransport/g' \
    core/src/main/java/org/apache/accumulo/core/rpc/ThriftUtil.java

# Use the packaged Apache parent and skip release archive and QA checks.
%pom_xpath_set pom:parent/pom:version 23
%pom_remove_plugin :sortpom-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :modernizer-maven-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :mavanagaiata
%pom_remove_plugin :maven-failsafe-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :warbucks-maven-plugin
%pom_remove_plugin :apilyzer-maven-plugin core
# Both executions generate JARs for the class loader tests.
%pom_remove_plugin :exec-maven-plugin start

# VFS 2.10 provides the current HttpClient 5 implementations alongside
# the HDFS provider. Keep both schemes registered in the class loader.
%pom_add_dep org.apache.commons:commons-vfs2-hdfs:any start
sed -i -e 's/provider.http.HttpFileProvider/provider.http5.Http5FileProvider/' \
    -e 's/provider.https.HttpsFileProvider/provider.http5s.Http5sFileProvider/' \
    start/src/main/java/org/apache/accumulo/start/classloader/vfs/AccumuloVFSClassLoader.java

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
