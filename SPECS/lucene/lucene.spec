# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           lucene
Version:        10.6.1
Release:        %autorelease
Summary:        Apache Lucene search library and query parsers
# UnicodeUtil.java reproduces the CVTUTF notice in LICENSE.txt.
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND MIT AND Python-2.0 AND LicenseRef-Unicode-CVTUTF
URL:            https://lucene.apache.org/
VCS:            git:https://github.com/apache/lucene.git
#!RemoteAsset:  sha256:fe66d56e04bf54c15a20de0e541a1a34746aceceff6eeb6cb433b338ef6905cb
Source0:        https://archive.apache.org/dist/lucene/java/%{version}/lucene-%{version}-src.tgz
#!RemoteAsset:  sha256:dae53cc2d25cab0d24aaed044769ba61808fb823d26e2148eca1ae155149bf68
Source1:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-core/%{version}/lucene-core-%{version}.pom
#!RemoteAsset:  sha256:f60206e4a16ff972f03862b9df9c364788008f1ee07d47077bc80ee6dd843e1f
Source2:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-codecs/%{version}/lucene-codecs-%{version}.pom
#!RemoteAsset:  sha256:4da6144541253b927c9dd34734a63cf824a0b5bfa80d7bce650cfa747fb9b3dc
Source3:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-analysis-common/%{version}/lucene-analysis-common-%{version}.pom
#!RemoteAsset:  sha256:e36854b48f46d4d3f2a1453381de3adec3654d56577afc73e5c1ce6b8afe47f3
Source4:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-expressions/%{version}/lucene-expressions-%{version}.pom
#!RemoteAsset:  sha256:e07e8337e8e2af6a5dc38cb0132aca665450b67655f2960ce10e6416c377f9bf
Source5:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-facet/%{version}/lucene-facet-%{version}.pom
#!RemoteAsset:  sha256:f0c359cffbfef50c0585534be83eb3b452973b9455b86e57ee50e5b37b90ed4d
Source6:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-queries/%{version}/lucene-queries-%{version}.pom
#!RemoteAsset:  sha256:a623b6d4dfb613ff1803138d6431466897ac573b650be50f7f0b585471d5c6fc
Source7:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-sandbox/%{version}/lucene-sandbox-%{version}.pom
#!RemoteAsset:  sha256:6f5ad9bca8ac2b9693358eb385bfb3c695ac880a923ff00683cd7074fd9c37d8
Source8:        https://maven.aliyun.com/repository/central/org/apache/lucene/lucene-queryparser/%{version}/lucene-queryparser-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=21
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)

%description
Lucene provides full-text indexing, language analyzers, codecs, faceting
and query parsing for Java applications.

%package expressions
Summary:        Expression compiler for Lucene

%description expressions
Compile JavaScript expressions to compute values for Lucene queries.

%prep
%autosetup
# Gradle uses JDK stubs to compile the multi-release source set. Build
# against the platform APIs supplied by the system Java compiler.
rm lucene/core/src/generated/jdk/jdk21-api.jar
cp -p %{SOURCE1} lucene/core/pom.xml
cp -p %{SOURCE2} lucene/codecs/pom.xml
cp -p %{SOURCE3} lucene/analysis/common/pom.xml
cp -p %{SOURCE4} lucene/expressions/pom.xml
cp -p %{SOURCE5} lucene/facet/pom.xml
cp -p %{SOURCE6} lucene/queries/pom.xml
cp -p %{SOURCE7} lucene/sandbox/pom.xml
cp -p %{SOURCE8} lucene/queryparser/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.lucene</groupId>
  <artifactId>lucene-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>lucene/core</module>
    <module>lucene/codecs</module>
    <module>lucene/analysis/common</module>
    <module>lucene/expressions</module>
    <module>lucene/facet</module>
    <module>lucene/queries</module>
    <module>lucene/sandbox</module>
    <module>lucene/queryparser</module>
  </modules>
</project>
EOF
%mvn_package :lucene-reactor __noinstall

# Gradle implementation dependencies have runtime scope in published POMs.
%pom_xpath_set "pom:dependency/pom:scope[.='runtime']" compile lucene/codecs lucene/expressions
for module in core codecs analysis/common expressions facet queries sandbox queryparser; do
    %pom_xpath_inject pom:project '
      <build>
        <sourceDirectory>src/java</sourceDirectory>
        <resources><resource><directory>src/resources</directory></resource></resources>
      </build>' "lucene/$module"
done
%mvn_package :lucene-expressions expressions

%build -a
# The foreign memory API was finalized in Java 22. Keep the base classes
# at the release level requested by Lucene and add the optimized providers.
cd lucene/core
find src/java21 -name '*.java' | sort > target/optimized.sources
javac --release 22 --add-modules jdk.incubator.vector -encoding UTF-8 \
    -cp target/classes -d target/optimized/META-INF/versions/22 @target/optimized.sources
echo 'Multi-Release: true' > target/optimized.mf
jar --update --file target/lucene-core-%{version}.jar --manifest target/optimized.mf \
    -C target/optimized META-INF

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%files expressions -f .mfiles-expressions
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
