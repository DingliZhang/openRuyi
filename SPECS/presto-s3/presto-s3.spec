# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           presto-s3
Version:        0.272
Release:        %autorelease
Summary:        Presto S3 filesystem for Hadoop
License:        Apache-2.0
URL:            https://github.com/prestodb/presto
VCS:            git:https://github.com/prestodb/presto.git
#!RemoteAsset:  sha256:dc15607cc76733f148e64b6faac11b7c2479cb38895e657f5aad45b11a7d5e50
Source0:        https://codeload.github.com/prestodb/presto/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
Source1:        presto-s3.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  maven-local
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-core)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-s3)
BuildRequires:  mvn(com.amazonaws:aws-java-sdk-sts)
BuildRequires:  mvn(com.facebook.airlift:configuration)
BuildRequires:  mvn(com.facebook.airlift:log)
BuildRequires:  mvn(com.facebook.airlift:stats)
BuildRequires:  mvn(com.facebook.presto.hadoop:hadoop-apache2)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(io.airlift:units)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(javax.validation:validation-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.weakref:jmxutils)

%description
The S3 filesystem from the Presto Hive connector exposes Amazon S3
through the Hadoop filesystem interface. It is packaged with the s3
classifier for applications embedding the filesystem, such as Flink.

%prep
%autosetup -n presto-%{version}
# Compile the standalone S3 filesystem and the classes it imports from
# the Presto modules, leaving the SQL engine to a full Presto build.
# Use the standard Maven builder for this single module.
rm -f .mvn/extensions.xml .mvn/maven.config .mvn/jvm.config
cp -p %{SOURCE1} pom.xml
sed -i 's/@VERSION@/%{version}/' pom.xml
out=src/main/java/com/facebook/presto
mkdir -p "$out"/{common,hive/{filesystem,aws,s3}}
cp -p presto-common/src/main/java/com/facebook/presto/common/Runtime{Metric,MetricName,Stats}.java "$out/common/"
hive=presto-hive-common/src/main/java/com/facebook/presto/hive
cp -p "$hive"/{CacheQuota,HiveFileContext,HiveFileInfo}.java "$out/hive/"
cp -p "$hive"/filesystem/ExtendedFileSystem.java "$out/hive/filesystem/"
hive=presto-hive-metastore/src/main/java/com/facebook/presto/hive
cp -p "$hive"/RetryDriver.java "$out/hive/"
cp -p "$hive"/aws/AbstractSdkMetricsCollector.java "$out/hive/aws/"
s3=presto-hive/src/main/java/com/facebook/presto/hive/s3
cp -p "$s3"/{HiveS3Config,S3ConfigurationUpdater,S3FileSystemType}.java "$out/hive/s3/"
cp -p "$s3"/PrestoS3{AclType,ConfigurationUpdater,FileSystem,FileSystemMetricCollector,FileSystemStats,SignerType,SseType,StorageClass}.java "$out/hive/s3/"

%mvn_package :presto-hive:jar:s3: __default

%files -f .mfiles
%doc README.md
%license LICENSE NOTICES

%changelog
%autochangelog
