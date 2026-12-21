# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global format_version 2.14.0

Name:           apache-parquet
Version:        1.18.2
Release:        %autorelease
Summary:        Java libraries for the Apache Parquet columnar file format
License:        Apache-2.0
URL:            https://parquet.apache.org/
VCS:            git:https://github.com/apache/parquet-java.git
#!RemoteAsset:  sha256:713252b84a1a1efb19bdaef1a36e8c2f49b7f2b4edc881f63f37e081a31c0938
Source0:        https://codeload.github.com/apache/parquet-java/tar.gz/refs/tags/apache-parquet-%{version}#/apache-parquet-%{version}.tar.gz
#!RemoteAsset:  sha256:e5b28a999b58fde4f790b2c6c5a017e728c20cecdab11591acb925ef8e6573be
Source1:        https://codeload.github.com/apache/parquet-format/tar.gz/refs/tags/apache-parquet-format-%{format_version}#/parquet-format-%{format_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Use Apache Commons Pool 2 for direct Hadoop codec pools.
Patch0:         2000-use-commons-pool2.patch
# Use the OpenCSV 5 parser and reader API in the command-line tools.
Patch3:         2003-use-opencsv-builders.patch
# Implement the additional Arrow 18 schema visitor methods.
Patch4:         2004-use-arrow18-visitor.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.beust:jcommander)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.api.grpc:proto-google-common-protos)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util)
BuildRequires:  mvn(com.opencsv:opencsv)
BuildRequires:  mvn(com.twitter.elephantbird:elephant-bird-core)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(io.airlift:aircompressor)
BuildRequires:  mvn(it.unimi.dsi:fastutil)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(net.openhft:zero-allocation-hashing)
BuildRequires:  mvn(org.apache.arrow:arrow-vector)
BuildRequires:  mvn(org.apache.avro:avro)
BuildRequires:  mvn(org.apache.commons:commons-pool2)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.hadoop:hadoop-annotations)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.thrift:libthrift) >= 0.18.1
BuildRequires:  mvn(org.apache:apache:pom:39)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.locationtech.jts:jts-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-reload4j)
BuildRequires:  mvn(org.tukaani:xz)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
BuildRequires:  tar
BuildRequires:  thrift-java
# InterningProtocol calls TProtocol.readUuid and writeUuid directly.
Requires:       mvn(org.apache.thrift:libthrift) >= 0.18.1

%description
Apache Parquet is a column-oriented file format for analytical workloads.
This package provides the Java file metadata, encodings, column readers and
writers, Hadoop integration, Variant data types, command-line tools and Arrow,
Avro and Protobuf support.

%prep
%autosetup -n parquet-java-apache-parquet-%{version} -p1
# Compile the schema from the independent Parquet format release.
mkdir format
root=parquet-format-apache-parquet-format-%{format_version}
tar -xf %{SOURCE1} --strip-components=1 -C format "$root/src/main/thrift/parquet.thrift" "$root/LICENSE" "$root/NOTICE"
%{_libexecdir}/thrift-java/thrift --gen java -out parquet-format-structures/src/main/java format/src/main/thrift/parquet.thrift
cp format/LICENSE LICENSE-format
cp format/NOTICE NOTICE-format
%pom_xpath_set pom:properties/pom:parquet.format.version %{format_version}
%pom_remove_plugin :thrift-maven-plugin parquet-format-structures

# The Thrift module requires Pig and is built after Hive in apache-parquet-thrift.
%pom_xpath_remove "pom:modules/pom:module[.='parquet-benchmarks' or .='parquet-thrift']"
%pom_xpath_remove pom:profiles . parquet-format-structures parquet-hadoop
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']" . parquet-arrow parquet-cli parquet-common parquet-encoding parquet-column parquet-hadoop parquet-avro parquet-variant parquet-protobuf
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" . parquet-protobuf
%pom_remove_plugin :maven-enforcer-plugin parquet-arrow parquet-generator parquet-common parquet-encoding parquet-column parquet-hadoop parquet-avro
%pom_remove_plugin :maven-license-plugin
%pom_remove_plugin :maven-failsafe-plugin
%pom_remove_plugin :maven-surefire-plugin
%pom_remove_plugin :buildnumber-maven-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :japicmp-maven-plugin
%pom_remove_plugin :maven-dependency-plugin . parquet-format-structures
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :avro-maven-plugin parquet-avro
%pom_remove_plugin :build-helper-maven-plugin parquet-avro
%pom_remove_plugin :protoc-jar-maven-plugin parquet-protobuf

# Keep the encoding, filter and version generators in the reactor. The
# release tag's commit supplies the version stamp without a Git checkout.
%pom_xpath_inject pom:properties '<buildNumber>78a8d3230eb4769db93de5f2f2e18363c04cae81</buildNumber>'
%mvn_package :parquet-generator __noinstall

# The runtime classifier is used by hadoop jar. Keep architecture-specific
# codec resources in the distribution JNI packages.
natives=$(xmvn-resolve org.xerial.snappy:snappy-java com.github.luben:zstd-jni \
    | sed 's|^|file:|' | paste -sd ' ')
%pom_xpath_inject "pom:filter[pom:artifact='*:*']/pom:excludes" \
    '<exclude>**/*.so</exclude>' parquet-cli
%pom_xpath_inject pom:transformers \
    "<transformer implementation=\"org.apache.maven.plugins.shade.resource.ManifestResourceTransformer\">
      <manifestEntries><Class-Path>$natives</Class-Path></manifestEntries>
    </transformer>" parquet-cli
%mvn_package :parquet-cli:jar:runtime: __default

# Keep the external dependencies of the Hadoop bundle on the system
# class path. The inherited relocations expect bundled upstream copies.
%pom_xpath_remove "pom:relocations/pom:relocation[pom:pattern='it.unimi.dsi' or pom:pattern='net.openhft']"
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-shade-plugin']/pom:executions/pom:execution/pom:configuration" \
    '<promoteTransitiveDependencies>true</promoteTransitiveDependencies>' parquet-hadoop-bundle

# Use the distribution libraries directly throughout the reactor.
%pom_remove_plugin :maven-shade-plugin parquet-format-structures parquet-column parquet-hadoop parquet-variant parquet-avro parquet-protobuf
%pom_change_dep net.sf.opencsv:opencsv com.opencsv:opencsv:any parquet-cli
%pom_change_dep log4j:log4j ch.qos.reload4j:reload4j:any parquet-cli
%pom_change_dep org.slf4j:slf4j-log4j12 org.slf4j:slf4j-reload4j:any parquet-cli
%pom_change_dep commons-pool:commons-pool org.apache.commons:commons-pool2:any parquet-hadoop
%pom_xpath_set pom:properties/pom:avro.version any

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE LICENSE-format NOTICE-format

%changelog
%autochangelog
