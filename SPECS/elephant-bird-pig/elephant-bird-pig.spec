# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           elephant-bird-pig
Version:        4.17
Release:        %autorelease
Summary:        Pig loaders and storage adapters for Elephant Bird
License:        Apache-2.0
URL:            https://github.com/twitter/elephant-bird
VCS:            git:https://github.com/twitter/elephant-bird.git
# The 4.17 release commit has no matching public tag.
%global commit  ca329d3d7592001ed2b442c8a3ecd81c4290eab7
#!RemoteAsset:  sha256:d3d18ce7dae937221a40d897b330a7f4244446b155b4e6de48b7e056912ba7c9
Source0:        https://codeload.github.com/twitter/elephant-bird/tar.gz/%{commit}#/elephant-bird-%{version}.tar.gz
# Initialize the deserializer inside the existing Thrift error handler.
Patch0:         2000-use-thrift-transport-api.patch
# Use the Pig 0.16 LoadCaster numeric methods.
Patch1:         2001-use-pig-load-caster.patch
# Use Pig strings for Thrift UUID values and map keys.
Patch2:         2002-thrift-uuid-conversion.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  pig/pom.xml
BuildOption(build):  -Phadoop2
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.googlecode.json-simple:json-simple)
BuildRequires:  mvn(com.twitter.elephantbird:elephant-bird-core)
BuildRequires:  mvn(com.twitter.elephantbird:elephant-bird-hadoop-compat)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(org.antlr:antlr)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.pig:pig::h2:)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.codehaus.jackson:jackson-mapper-asl)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

Requires:       mvn(org.apache.pig:pig)

%description
Elephant Bird provides Pig loaders, storage adapters and user-defined
functions for Hadoop, Protocol Buffers and Thrift.

%prep
# Pig depends on the separately built Elephant Bird core through Parquet.
%autosetup -p1 -n elephant-bird-%{commit}
%pom_xpath_set pom:properties/pom:apache.hadoop2.version any
%pom_xpath_remove pom:build . pig
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:artifactId='log4j' or pom:artifactId='easymock']" pig
%pom_add_dep commons-cli:commons-cli pig
%pom_add_dep commons-logging:commons-logging pig

%files -f .mfiles
%doc Readme.md Changes.md
%license LICENSE

%changelog
%autochangelog
