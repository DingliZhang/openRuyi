# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           tez
Version:        0.10.5
Release:        %autorelease
Summary:        Distributed data processing on Apache Hadoop YARN
License:        Apache-2.0
URL:            https://tez.apache.org/
VCS:            git:https://github.com/apache/tez.git
#!RemoteAsset:  sha256:d2e215b1c60d243dbaa589113dcab8631120e0d8d27f830a84f6952a8f672570
Source0:        https://archive.apache.org/dist/tez/%{version}/apache-tez-%{version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Use Hadoop 3.5's Jersey 2 client and timeline JSON field names.
Patch0:         1000-backport-jersey2-timeline-client.patch
# Use a Duration for the Tez shuffle connection timeout.
Patch1:         2000-preserve-shuffle-connect-timeout.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  protobuf-25-compiler
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(com.sun.jersey:jersey-client)
BuildRequires:  mvn(com.sun.jersey:jersey-json)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.netty:netty-all)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(javax.ws.rs:javax.ws.rs-api)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.hadoop:hadoop-annotations)
BuildRequires:  mvn(org.apache.hadoop:hadoop-auth)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-shuffle)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-server-nodemanager)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-server-tests::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-server-timeline-pluginstorage)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-server-web-proxy)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.asynchttpclient:async-http-client)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-client)
BuildRequires:  mvn(org.glassfish.jersey.inject:jersey-hk2)
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-reload4j)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)

%description
Tez executes directed acyclic graphs on Hadoop YARN. These libraries
provide the client API, application master, runtime, MapReduce adapter
and history plugins. It also includes the YARN timeline services,
history parser, job analyzer and examples.

%prep
%autosetup -n apache-tez-%{version}-src -p1
# The release tarball does not contain the Git repository.
%pom_remove_plugin :buildnumber-maven-plugin
%pom_xpath_inject pom:properties '<buildNumber>60f3a013e904de3049e22b1a6784a51e5339bfcd</buildNumber>'
%pom_xpath_remove pom:manifestEntries/pom:Build-Path
# The dashboard needs npm. Skip its build, documentation and external tests.
%pom_xpath_remove "pom:modules/pom:module[.='tez-ext-service-tests' or .='tez-ui' or .='docs']"
%pom_xpath_remove pom:profiles hadoop-shim-impls tez-plugins tez-tools/analyzers
%pom_xpath_inject pom:project '<modules><module>hadoop-shim-2.8</module></modules>' hadoop-shim-impls
%pom_xpath_inject pom:project '<modules><module>tez-protobuf-history-plugin</module><module>tez-yarn-timeline-history</module><module>tez-yarn-timeline-history-with-acls</module><module>tez-yarn-timeline-cache-plugin</module><module>tez-yarn-timeline-history-with-fs</module><module>tez-history-parser</module><module>tez-aux-services</module></modules>' tez-plugins

%pom_xpath_inject pom:project '<modules><module>job-analyzer</module></modules>' tez-tools/analyzers
%pom_disable_module tez-javadoc-tools tez-tools
%pom_change_dep javax.servlet:javax.servlet-api ::any tez-dag
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin -r :protoc-jar-maven-plugin
%pom_remove_plugin -r :maven-antrun-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"
%pom_xpath_remove "pom:dependency[pom:artifactId='tez-dag']/pom:scope" tez-tests
%pom_xpath_remove -r "pom:dependency[pom:scope='test' or pom:type='test-jar' or pom:groupId='junit']"

# ATSImportTool uses the Jersey 1 client API directly.
%pom_add_dep com.sun.jersey:jersey-client tez-plugins/tez-history-parser

# Both modules contain the same class. The common module depends on the API.
rm tez-common/src/main/java/org/apache/tez/common/Preconditions.java

# The timeline reader uses JAX-RS to read JSON strings and Jettison to
# parse them. Jersey's HK2 injection provider is required at runtime.
%pom_change_dep com.sun.jersey:jersey-client org.glassfish.jersey.core:jersey-client:any tez-api
%pom_add_dep javax.ws.rs:javax.ws.rs-api tez-api
%pom_add_dep org.glassfish.jersey.inject:jersey-hk2::runtime tez-api

# Hive's Hadoop23Shims imports MiniTezCluster in its main sources.
# Compile that helper alone and attach it under the upstream classifier.
%pom_change_dep :hadoop-mapreduce-client-shuffle :::compile tez-tests
%pom_add_dep org.apache.hadoop:hadoop-common:any tez-tests '<classifier>tests</classifier>'
%pom_add_dep org.apache.hadoop:hadoop-yarn-server-tests:any tez-tests '<classifier>tests</classifier>'
%pom_add_dep org.apache.hadoop:hadoop-yarn-server-nodemanager tez-tests
%pom_xpath_remove pom:build tez-tests
%pom_xpath_inject pom:project '
  <packaging>pom</packaging>
  <build>
    <sourceDirectory>src/test/java</sourceDirectory>
    <plugins>
      <plugin>
        <artifactId>maven-compiler-plugin</artifactId>
        <executions><execution>
          <phase>compile</phase>
          <goals><goal>compile</goal></goals>
          <configuration>
            <includes><include>org/apache/tez/test/MiniTezCluster.java</include></includes>
          </configuration>
        </execution></executions>
      </plugin>
      <plugin>
        <artifactId>maven-jar-plugin</artifactId>
        <executions><execution>
          <phase>package</phase>
          <goals><goal>jar</goal></goals>
          <configuration><classifier>tests</classifier></configuration>
        </execution></executions>
      </plugin>
    </plugins>
  </build>' tez-tests

%build -p
%mvn_package "org.apache.tez:tez-tests:jar:tests:" __default

# Generate the protocol bindings using the same compiler as Hive.
for module in tez-api tez-runtime-internals tez-runtime-library tez-mapreduce \
              tez-dag tez-plugins/tez-protobuf-history-plugin; do
    %{_libexecdir}/protobuf-25/protoc -I "$module/src/main/proto" \
        -I tez-api/src/main/proto -I tez-runtime-internals/src/main/proto \
        --java_out="$module/src/main/java" "$module"/src/main/proto/*.proto
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
