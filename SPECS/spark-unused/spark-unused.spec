# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           spark-unused
Version:        1.0.0
Release:        %autorelease
Summary:        Maven dependency marker used by Apache Spark
License:        Apache-2.0
URL:            https://spark.apache.org/
VCS:            git:https://github.com/apache/spark.git
#!RemoteAsset:  sha256:4f0bcc57995c466e871e9ff03940188f2a66aa5ed36076d66e81886635c79824
Source0:        https://maven.aliyun.com/repository/central/org/spark-project/spark/unused/%{version}/unused-%{version}.pom
# Unmodified source from org.spark-project.spark:unused:jar:sources:1.0.0
# SHA256 of the upstream sources archive is 8f970fe527500e7cea29d64b002aab1e320f7d1a6c5096eaf6229156c3399f6b.
Source1:        UnusedStubClass.java
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:9)

%description
Spark uses this Maven artifact as a marker to order dependencies in
its assembly builds. The class is the original marker from SPARK-3812.

%prep
%setup -q -c -T
cp -p %{SOURCE0} pom.xml
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-gpg-plugin
install -Dp -m 644 %{SOURCE1} src/main/java/org/apache/spark/unused/UnusedStubClass.java

%files -f .mfiles

%changelog
%autochangelog
