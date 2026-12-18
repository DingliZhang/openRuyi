# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           lucene
Version:        8.11.4
Release:        %autorelease
Summary:        Apache Lucene search library and query parsers
# UnicodeUtil.java reproduces the CVTUTF notice in LICENSE.txt.
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND MIT AND Python-2.0 AND LicenseRef-Unicode-CVTUTF
URL:            https://lucene.apache.org/
VCS:            git:https://github.com/apache/lucene-solr.git
#!RemoteAsset:  sha256:15e880c2353c8a24179c9b6730d66d668ca2996ef6b536dc4287ceec4fa7f105
Source0:        https://archive.apache.org/dist/lucene/java/%{version}/lucene-%{version}-src.tgz
#!RemoteAsset:  sha256:00cef5c9872c655f53e5c5f3dfeee9d2ddc6a7e470c58e46f2ab4a2c5016b876
Source1:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-solr-grandparent/%{version}/lucene-solr-grandparent-%{version}.pom
#!RemoteAsset:  sha256:dd355513eb83c35b57a56ca4cd5efee07d01a9c05782d621c9a55194ca203b69
Source2:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-parent/%{version}/lucene-parent-%{version}.pom
#!RemoteAsset:  sha256:1b0626751566a641c38a4c95b92faa033560795a7e302ff2387293c06271590f
Source3:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-core/%{version}/lucene-core-%{version}.pom
#!RemoteAsset:  sha256:d20d88ea1fb724be7e09aa1c180875b0d77165aadb579a1fbe6ebb5babfaac09
Source4:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-codecs/%{version}/lucene-codecs-%{version}.pom
#!RemoteAsset:  sha256:d74cb4dfa36fa80c832818b295b6f28c3769e54e329b79aec3d0256fe173b1a8
Source5:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-test-framework/%{version}/lucene-test-framework-%{version}.pom
#!RemoteAsset:  sha256:bb65e02f256d548d95462db80e6539cc4508440719996051e2b6baa7db5011d9
Source6:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-analyzers-common/%{version}/lucene-analyzers-common-%{version}.pom
#!RemoteAsset:  sha256:a0edf3b65932a2d8da3728e6ea842881a6c61b4909f53e2e1908739506cac107
Source7:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-expressions/%{version}/lucene-expressions-%{version}.pom
#!RemoteAsset:  sha256:4478c357b565f3e3eddca5a595dc3375911a5b7636977b12e1ac519f067954a1
Source8:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-queries/%{version}/lucene-queries-%{version}.pom
#!RemoteAsset:  sha256:17d372e469711c03e6201622948dbabf09b7978d9afe003643c6307635615377
Source9:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-sandbox/%{version}/lucene-sandbox-%{version}.pom
#!RemoteAsset:  sha256:5ac288f07f13238784ad1b1c4953fd8db847ec2d5a74874009bda5755c39e2fd
Source10:       https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-queryparser/%{version}/lucene-queryparser-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

# Use the runner's method name for the test reproduction command.
Patch0:         2000-reproduce-randomized-test-method.patch
# Use region time zones for randomized tests on recent JDKs.
Patch1:         2001-use-region-time-zone-ids.patch

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  antlr4
BuildRequires:  maven-local
BuildRequires:  mvn(com.carrotsearch.randomizedtesting:randomizedtesting-runner)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.hamcrest:hamcrest-core)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)

%description
Apache Lucene provides full-text indexing and search, language analyzers,
query parsers and additional query types. This release provides the Lucene
8 interfaces used by H2.

%package expressions
Summary:        Expression compiler for Lucene

%description expressions
Compile JavaScript expressions to compute values for Lucene queries.

%package test-framework
Summary:        Randomized test framework for Lucene

%description test-framework
Lucene test utilities and randomized test cases.

%prep
%autosetup -c -N
mv lucene-%{version} lucene
%autopatch -p1
# The source distribution uses Ant. Its published POMs contain the
# module dependencies and dependency management for the same release.
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} lucene/pom.xml
cp -p %{SOURCE3} lucene/core/pom.xml
cp -p %{SOURCE4} lucene/codecs/pom.xml
cp -p %{SOURCE5} lucene/test-framework/pom.xml
cp -p %{SOURCE6} lucene/analysis/common/pom.xml
cp -p %{SOURCE7} lucene/expressions/pom.xml
cp -p %{SOURCE8} lucene/queries/pom.xml
cp -p %{SOURCE9} lucene/sandbox/pom.xml
cp -p %{SOURCE10} lucene/queryparser/pom.xml
%pom_disable_module solr
%pom_remove_plugin :maven-enforcer-plugin
%pom_xpath_replace pom:project/pom:modules '
  <modules>
    <module>core</module>
    <module>codecs</module>
    <module>test-framework</module>
    <module>analysis/common</module>
    <module>expressions</module>
    <module>queries</module>
    <module>sandbox</module>
    <module>queryparser</module>
  </modules>' lucene

# Use matching generator and runtime versions for the expression language.
%pom_xpath_set "pom:dependency[pom:artifactId='antlr4-runtime']/pom:version" any
(
    cd lucene/expressions/src/java/org/apache/lucene/expressions/js
    rm Javascript{Lexer,Parser,Visitor,BaseVisitor}.java
    antlr4 -package org.apache.lucene.expressions.js -no-listener -visitor Javascript.g4
    # The upstream target keeps the generated classes package private.
    sed -Ei 's/^public (interface|class) (Javascript[A-Za-z]+)/\1 \2/' Javascript{Lexer,Parser,Visitor,BaseVisitor}.java
)

# The test framework itself depends on core and codecs. Compile their
# upstream tests alongside the framework to avoid a reactor cycle.
for module in core codecs; do
    cp -a lucene/$module/src/test/. lucene/test-framework/src/test/
    rm -r lucene/$module/src/test
done
%pom_xpath_inject pom:project '
  <build>
    <sourceDirectory>src/java</sourceDirectory>
    <testSourceDirectory>src/test</testSourceDirectory>
    <resources><resource><directory>src/resources</directory></resource></resources>
    <testResources>
      <testResource>
        <directory>src/test</directory>
        <excludes><exclude>**/*.java</exclude></excludes>
      </testResource>
    </testResources>
  </build>' lucene
%pom_add_plugin :maven-surefire-plugin lucene '
  <configuration><argLine>-Xmx1g -XX:ActiveProcessorCount=4</argLine></configuration>'
for module in analysis/common expressions queries sandbox queryparser; do
    %pom_add_dep 'org.apache.lucene:lucene-test-framework:${project.version}:test' lucene/$module
done
for module in expressions queries sandbox queryparser; do
    %pom_add_dep 'org.apache.lucene:lucene-analyzers-common:${project.version}:test' lucene/$module
done
%pom_add_dep 'org.apache.lucene:lucene-expressions:${project.version}:test' lucene/queries
# Lucene's parent excludes these transitives from the expressions library.
%pom_add_dep org.antlr:antlr4-runtime:any:test lucene/queries
%pom_add_dep org.ow2.asm:asm:any:test lucene/queries
%pom_add_dep org.ow2.asm:asm-commons:any:test lucene/queries

%mvn_package :lucene-expressions expressions
%mvn_package :lucene-test-framework test-framework

%files -f .mfiles
%doc lucene/README.txt
%license lucene/LICENSE.txt lucene/NOTICE.txt

%files expressions -f .mfiles-expressions
%license lucene/LICENSE.txt lucene/NOTICE.txt

%files test-framework -f .mfiles-test-framework
%license lucene/LICENSE.txt lucene/NOTICE.txt

%changelog
%autochangelog
