# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           elephant-bird
Version:        4.4
Release:        %autorelease
Summary:        Hadoop input and output formats for Protobuf and Thrift
License:        Apache-2.0
URL:            https://github.com/twitter/elephant-bird
VCS:            git:https://github.com/twitter/elephant-bird.git
#!RemoteAsset:  sha256:d469fcd46224622664ec4477da771bb66a565fa8950b74c48ee480b0cc92c0b7
Source0:        https://codeload.github.com/twitter/elephant-bird/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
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
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  protobuf-devel
BuildRequires:  thrift-java

%description
Elephant Bird provides Hadoop input and output formats and serializers for
Protocol Buffers and Thrift. This package contains the core library and
Hadoop compatibility layer used by Apache Parquet.

%prep
%autosetup -p1 -n %{name}-%{name}-%{version}
# The source release embeds a repository of earlier releases.
rm -rf repo
# Build the two upstream libraries that precede Parquet and Hive.
%pom_xpath_set pom:properties/pom:apache.hadoop2.version any
%pom_xpath_remove "pom:modules/pom:module[.!='core' and .!='hadoop-compat']"
%pom_xpath_remove pom:build . core
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:artifactId='slf4j-simple' or pom:artifactId='junit' or pom:artifactId='ant']" core
%pom_add_dep javax.annotation:javax.annotation-api core
%pom_add_dep commons-codec:commons-codec core
%pom_add_dep commons-logging:commons-logging core
# Use the compilers paired with the distribution Java runtimes.
pushd core/src/main
protoc --proto_path=protobuf --java_out=java protobuf/*.proto
for schema in thrift/*.thrift; do
    %{_libexecdir}/thrift-java/thrift --gen java -out java "$schema"
done
popd

%files -f .mfiles
%doc Readme.md Changes.md
%license LICENSE

%changelog
%autochangelog
