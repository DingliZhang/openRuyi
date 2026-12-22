# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           calcite
Version:        1.42.0
Release:        %autorelease
Summary:        SQL parser, query optimizer and relational algebra libraries
License:        Apache-2.0
URL:            https://calcite.apache.org/
VCS:            git:https://github.com/apache/calcite.git
#!RemoteAsset:  sha256:51f1f4332ab7be1684ca7fdf1062406d18480ffdd18ac48b494043b27205aea2
Source0:        https://codeload.github.com/apache/calcite/tar.gz/refs/tags/calcite-%{version}#/calcite-calcite-%{version}.tar.gz
#!RemoteAsset:  sha256:df22f1a4061de8629c45e58a85ae946dca1ffe4345c9d242dbc607fd7cc5d1dc
Source1:        https://maven.aliyun.com/repository/central/org/apache/calcite/calcite-linq4j/%{version}/calcite-linq4j-%{version}.pom
#!RemoteAsset:  sha256:172acc30c93357b1eb5ba7f42ea69aae54c9277f0077d581d48abd202b656b70
Source2:        https://maven.aliyun.com/repository/central/org/apache/calcite/calcite-core/%{version}/calcite-core-%{version}.pom
#!RemoteAsset:  sha256:d84eb2a4a68da9afbd665d9f655b4d3226d416ac246c3c4d5d66713724998e31
Source3:        https://maven.aliyun.com/repository/central/org/apache/calcite/calcite-druid/%{version}/calcite-druid-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  fmpp
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.uzaygezen:uzaygezen-core)
BuildRequires:  mvn(com.jayway.jsonpath:json-path)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(net.hydromatic:aggdesigner-algorithm)
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(org.apache.calcite.avatica:avatica-core)
BuildRequires:  mvn(org.apache.commons:commons-dbcp2)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.datasketches:datasketches-java)
BuildRequires:  mvn(org.apiguardian:apiguardian-api)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.codehaus.janino:commons-compiler)
BuildRequires:  mvn(org.codehaus.janino:janino)
BuildRequires:  mvn(org.immutables:value)
BuildRequires:  mvn(org.immutables:value-annotations)
BuildRequires:  mvn(org.locationtech.jts.io:jts-io-common)
BuildRequires:  mvn(org.locationtech.jts:jts-core)
BuildRequires:  mvn(org.locationtech.proj4j:proj4j)
BuildRequires:  mvn(org.locationtech.proj4j:proj4j-epsg)
BuildRequires:  mvn(org.jooq:joou-java-6)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Apache Calcite supplies a SQL parser and validator, relational algebra,
a query optimizer and a JDBC driver. It includes the LINQ binding for
Java and the Druid adapter.

%prep
%autosetup -n %{name}-%{name}-%{version}
rm gradle/wrapper/gradle-wrapper.jar
cp -p %{SOURCE1} linq4j/pom.xml
cp -p %{SOURCE2} core/pom.xml
cp -p %{SOURCE3} druid/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.calcite</groupId>
  <artifactId>calcite-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>linq4j</module>
    <module>core</module>
    <module>druid</module>
  </modules>
</project>
EOF
%mvn_package :calcite-reactor __noinstall
%pom_xpath_set "pom:dependency/pom:scope[.='runtime']" compile linq4j core druid
# The CRS transform looks up the EPSG data set at runtime.
%pom_add_dep org.locationtech.proj4j:proj4j-epsg:any:runtime core
# DataSketches now uses the Apache namespace and a default constructor.
%pom_change_dep com.yahoo.datasketches:sketches-core org.apache.datasketches:datasketches-java core
sed -i -e 's/com\.yahoo\.sketches\.hll/org.apache.datasketches.hll/' \
    -e 's/HllSketch.builder().build()/new HllSketch()/' \
    core/src/main/java/org/apache/calcite/profile/ProfilerImpl.java

%pom_add_dep com.google.code.findbugs:jsr305:any:provided core druid
%pom_add_dep org.immutables:value-annotations:any:provided core druid
%pom_add_dep org.immutables:value:any:provided core druid
for module in core druid; do
    %pom_add_plugin :maven-compiler-plugin "$module" '
      <configuration>
        <annotationProcessors>
          <annotationProcessor>org.immutables.processor.ProxyProcessor</annotationProcessor>
        </annotationProcessors>
      </configuration>'
done

# Generate the same driver constants and include the parser templates for
# downstream dialects such as Flink SQL.
cp -a core/src/main/version/. core/src/main/java/
IFS=. read -r major minor patch <<< "%{version}"
sed -i -e 's/1.0.0-unprocessed-SNAPSHOT/%{version}/g' \
    -e "/:major/s/[0-9]\+/$major/" -e "/:minor/s/[0-9]\+/$minor/" \
    core/src/main/java/org/apache/calcite/jdbc/CalciteDriverVersion.java
rm core/src/main/resources/version/org-apache-calcite-jdbc.properties
cp -a core/src/main/codegen core/src/main/resources/

%build -p
codegen=$PWD/core/src/main/codegen
fmpp -C "$codegen/config.fmpp" -S "$codegen/templates" -O core/target/generated-parser \
    -D "tdd($codegen/config.fmpp), default: tdd($codegen/default_config.fmpp)"
parser=core/src/main/java/org/apache/calcite/sql/parser/impl
mkdir -p "$parser"
java -cp "$(xmvn-resolve net.java.dev.javacc:javacc)" javacc -STATIC=false -LOOKAHEAD:1 \
    -OUTPUT_DIRECTORY:"$parser" core/target/generated-parser/javacc/Parser.jj

# JavaCC guards returns to keep the following switch breaks reachable.
# Use constant conditions so javac can prove the quantifier bounds and
# the result of a non-star row expression have been assigned.
sed -i '/SqlNode \(PatternFactor\|AtomicRowExpression\)() /,/^}$/s/if ("" != null)/if (true)/g' \
    "$parser/SqlParserImpl.java"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
