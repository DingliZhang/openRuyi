# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 3.4.1-2
%global hadoop_version 3.5.0

Name:           presto-hadoop-apache2
Version:        3.4.1.2
Release:        %autorelease
Summary:        Hadoop filesystem adapters for Presto
License:        Apache-2.0
URL:            https://github.com/prestodb/presto-hadoop-apache
VCS:            git:https://github.com/prestodb/presto-hadoop-apache.git
#!RemoteAsset:  sha256:4ceaac5e50da688a5db8071da5585cafb8adbc25cdb745f724ba5ea4188d77c0
Source0:        https://codeload.github.com/prestodb/presto-hadoop-apache/tar.gz/refs/tags/%{upstream_version}#/%{name}-%{upstream_version}.tar.gz
#!RemoteAsset:  sha256:45328a7e5a8fb29ca8503f33e5f0269f8fbbce8824ec9127426aad6d1d9af023
Source1:        https://downloads.apache.org/hadoop/common/hadoop-%{hadoop_version}/hadoop-%{hadoop_version}-src.tar.gz
# Downstream: use Hadoop 3.5 cache APIs and native system libraries.
Patch0:         2000-integrate-system-hadoop.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(com.facebook.airlift:airbase:pom:)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.hadoop:hadoop-annotations)
BuildRequires:  mvn(org.apache.hadoop:hadoop-auth)
BuildRequires:  mvn(org.apache.hadoop:hadoop-azure)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common) = %{hadoop_version}
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j)
BuildRequires:  mvn(org.slf4j:log4j-over-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-jdk14)

Requires:       hadoop
Requires:       zstd

%description
Presto provides Hadoop filesystem integration, its own filesystem cache and
a private copy of Hadoop with relocated dependencies for use by connectors.

%prep
%autosetup -N -n presto-hadoop-apache-%{upstream_version}
# Recompile the Hadoop class that hosts the cache extension. Apply changes
# here only, leaving the distribution's shared Hadoop libraries untouched.
fs=src/main/java/org/apache/hadoop/fs/FileSystem.java
tar -xOf %{SOURCE1} hadoop-%{hadoop_version}-src/hadoop-common-project/hadoop-common/"$fs" > "$fs"
%autopatch -p1
rm -rf src/main/resources/nativelib
sed -i -e 's|@HADOOP_LIB@|%{_libexecdir}/hadoop/lib/native|g' -e 's|@LIBDIR@|%{_libdir}|g' \
    src/main/java/com/facebook/presto/hadoop/HadoopNative.java

%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_change_dep jakarta.annotation:jakarta.annotation-api ::3
# Flink still resolves this adapter under its earlier Maven artifact name.
%mvn_alias com.facebook.presto.hadoop:hadoop-apache com.facebook.presto.hadoop:hadoop-apache2
%pom_xpath_set pom:createSourcesJar false
# Native transports link to the original Netty namespace. The relocated
# Netty copy uses the JDK transport, as in the Flink filesystem plugins.
%pom_xpath_inject "pom:filter[pom:artifact='*:*']/pom:excludes" \
    '<exclude>META-INF/native/libnetty_*</exclude><exclude>META-INF/native/netty_*</exclude>'
%pom_xpath_set pom:properties/pom:dep.hadoop.version %{hadoop_version}
# Keep the locally rebuilt FileSystem and nested classes in the private JAR.
%pom_xpath_inject "pom:filter[pom:artifact='org.apache.hadoop:hadoop-common']/pom:excludes" \
    '<exclude>org/apache/hadoop/fs/FileSystem.class</exclude><exclude>org/apache/hadoop/fs/FileSystem$*.class</exclude>'
%pom_add_dep com.fasterxml.jackson.core:jackson-databind:any
%pom_add_dep org.apache.hadoop:hadoop-annotations:any
%pom_add_dep org.apache.hadoop:hadoop-auth:any
%pom_add_dep com.google.code.findbugs:jsr305:any
%pom_add_dep commons-codec:commons-codec:any
%pom_add_dep org.apache.httpcomponents:httpclient:any

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
