# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

# Pig needs Hive and Parquet. Build the Thrift adapter after both.
Name:           apache-parquet-thrift
Version:        1.17.1
Release:        %autorelease
Summary:        Apache Parquet support for Thrift objects
License:        Apache-2.0
URL:            https://parquet.apache.org/
VCS:            git:https://github.com/apache/parquet-java.git
#!RemoteAsset:  sha256:bf68ed249a828213e4b18de8de3865e2f4edbb856cd19057b2f559a7c9e8f1e5
Source0:        https://codeload.github.com/apache/parquet-java/tar.gz/refs/tags/apache-parquet-%{version}#/apache-parquet-%{version}.tar.gz
# Match the Java enum metadata value used by THRIFT-5653.
Patch0:         2000-map-thrift-enum-id.patch
# Round-trip UUID fields in generated Thrift records.
Patch1:         2001-thrift-uuid-protocol.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f parquet-thrift/pom.xml
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(com.googlecode.json-simple:json-simple)
BuildRequires:  mvn(com.twitter.elephantbird:elephant-bird-core)
BuildRequires:  mvn(com.twitter.elephantbird:elephant-bird-pig)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.parquet:parquet-column)
BuildRequires:  mvn(org.apache.parquet:parquet-common)
BuildRequires:  mvn(org.apache.parquet:parquet-hadoop)
BuildRequires:  mvn(org.apache.parquet:parquet-jackson)
BuildRequires:  mvn(org.apache.pig:pig)
BuildRequires:  mvn(org.apache.pig:pig::h2:)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.apache:apache:pom:33)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  thrift-java

%description
Apache Parquet Thrift reads and writes Thrift objects in Parquet files
and supports schema projection and tuple conversion for Apache Pig.

%prep
%autosetup -p1 -n parquet-java-apache-parquet-%{version}
%pom_xpath_set pom:properties/pom:thrift.executable %{_libexecdir}/thrift-java/thrift
thrift_version="$(rpm -q --qf '%%{VERSION}' thrift-java)"
%pom_xpath_set pom:properties/pom:thrift.version "$thrift_version"
%pom_xpath_remove pom:build/pom:plugins
%pom_xpath_remove pom:profiles
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']" . parquet-thrift
%pom_remove_plugin :maven-enforcer-plugin parquet-thrift
%pom_remove_plugin :thrift-maven-plugin parquet-thrift
%pom_remove_plugin :maven-shade-plugin parquet-thrift
# Pig builds its Parquet adapter together with the interfaces it implements.
%pom_change_dep org.apache.parquet:parquet-pig org.apache.pig:pig:any parquet-thrift

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
