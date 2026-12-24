# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           elephant-bird
Version:        4.17
Release:        %autorelease
Summary:        Hadoop input and output formats for Protobuf and Thrift
License:        Apache-2.0
URL:            https://github.com/twitter/elephant-bird
VCS:            git:https://github.com/twitter/elephant-bird.git
# The 4.17 release commit has no matching public tag.
%global commit  ca329d3d7592001ed2b442c8a3ecd81c4290eab7
#!RemoteAsset:  sha256:d3d18ce7dae937221a40d897b330a7f4244446b155b4e6de48b7e056912ba7c9
Source0:        https://codeload.github.com/twitter/elephant-bird/tar.gz/%{commit}#/elephant-bird-%{version}.tar.gz
# Match the protocol and transport API of the Thrift generator.
Patch0:         2000-use-thrift-transport-api.patch
# Adapt the self-referential Thrift metadata bound and UUID fields.
Patch1:         2001-use-thrift-metadata-api.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Phadoop2
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.googlecode.json-simple:json-simple)
BuildRequires:  mvn(com.hadoop.gplcompression:hadoop-lzo)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  protobuf-devel

%description
Elephant Bird provides Hadoop input and output formats and serializers for
Protocol Buffers and Thrift. This package contains the core library and
Hadoop compatibility layer used by Apache Parquet.

%prep
%autosetup -p1 -n elephant-bird-%{commit}
# Build the two upstream libraries that precede Parquet and Hive.
%pom_xpath_set pom:properties/pom:apache.hadoop2.version any
%pom_xpath_remove "pom:modules/pom:module[.!='core' and .!='hadoop-compat']"
%pom_xpath_remove pom:build . core
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:artifactId='slf4j-simple' or pom:artifactId='junit' or pom:artifactId='ant']" core
%pom_add_dep commons-codec:commons-codec core
%pom_add_dep commons-logging:commons-logging core
# Use the upstream implementation for Thrift 0.9 and later. The Thrift
# IDL files moved to the test tree in this release.
cp -pr core/thrift9/src/main/java/. core/src/main/java/
pushd core/src/main
protoc --proto_path=protobuf --java_out=java protobuf/*.proto
popd

%files -f .mfiles
%doc Readme.md Changes.md
%license LICENSE

%changelog
%autochangelog
