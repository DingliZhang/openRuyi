# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-iceberg
Version:        1.9.1
Release:        %autorelease
Summary:        Table format for large analytic data sets
License:        Apache-2.0 AND CC0-1.0
URL:            https://iceberg.apache.org/
VCS:            git:https://github.com/apache/iceberg.git
#!RemoteAsset:  sha256:fce3a8d5b70b57ce1edafec4b408d1b31484e68742b3efb82d1132021f457e45
Source0:        https://codeload.github.com/apache/iceberg/tar.gz/refs/tags/%{name}-%{version}#/iceberg-%{version}.tar.gz
#!RemoteAsset:  sha256:351e2a160a3b5812f4d13d2d0bd7212cc534e1f9f05655c138150f1d65ee7c7c
Source1:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-bundled-guava/%{version}/iceberg-bundled-guava-%{version}.pom
#!RemoteAsset:  sha256:beda9f340fdd4f8c72ba500f9da7fb2d7bec744687879c0f75ff2c3ec2ea1288
Source2:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-api/%{version}/iceberg-api-%{version}.pom
#!RemoteAsset:  sha256:953ac2d6149d783c1674cc5752b618c3658f47a5821e22af13f9293565c2eb67
Source3:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-common/%{version}/iceberg-common-%{version}.pom
#!RemoteAsset:  sha256:77c3cb00c654458406a5a787e945f4e95961d13bdd404239a3859fe6dce8311f
Source4:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-core/%{version}/iceberg-core-%{version}.pom
#!RemoteAsset:  sha256:17489fef02364b2aa346e53d3bbf33429ae341817b0bff0d4cdf984bb5d184c4
Source5:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-orc/%{version}/iceberg-orc-%{version}.pom
#!RemoteAsset:  sha256:5c5e1a874bcd7530548975c6963eb0697e3a15686d9d09fc952536c573d87e21
Source6:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-parquet/%{version}/iceberg-parquet-%{version}.pom
#!RemoteAsset:  sha256:cdbac397c91bf6559ceb019019bc73c2fdc82fe38c9e2b2a74855051a82949cd
Source7:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-data/%{version}/iceberg-data-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(io.airlift:aircompressor)
BuildRequires:  mvn(org.apache.avro:avro)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.orc:orc-core::nohive:)
BuildRequires:  mvn(org.apache.parquet:parquet-avro)
BuildRequires:  mvn(org.immutables:value)
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
Apache Iceberg is a table format for large analytic data sets. These
Java libraries provide table management, catalog access and support for
Avro, ORC and Parquet files on Hadoop.

%prep
%autosetup -n iceberg-%{name}-%{version}
# Build the production source sets from build.gradle using their published POMs.
cp -p %{SOURCE1} bundled-guava/pom.xml
cp -p %{SOURCE2} api/pom.xml
cp -p %{SOURCE3} common/pom.xml
cp -p %{SOURCE4} core/pom.xml
cp -p %{SOURCE5} orc/pom.xml
cp -p %{SOURCE6} parquet/pom.xml
cp -p %{SOURCE7} data/pom.xml
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.iceberg</groupId>
  <artifactId>iceberg-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>bundled-guava</module>
    <module>api</module>
    <module>common</module>
    <module>core</module>
    <module>orc</module>
    <module>parquet</module>
    <module>data</module>
  </modules>
</project>
POM
%mvn_package :iceberg-reactor __noinstall

# Iceberg and Hive use the relocated Guava namespace in their Java sources.
%pom_add_dep com.google.guava:guava bundled-guava '<optional>true</optional>'
%pom_add_plugin :maven-shade-plugin bundled-guava '
  <executions>
    <execution>
      <phase>package</phase>
      <goals><goal>shade</goal></goals>
      <configuration>
        <createDependencyReducedPom>false</createDependencyReducedPom>
        <minimizeJar>true</minimizeJar>
        <artifactSet>
          <includes><include>com.google.guava:*</include></includes>
        </artifactSet>
        <relocations>
          <relocation>
            <pattern>com.google.common</pattern>
            <shadedPattern>org.apache.iceberg.relocated.com.google.common</shadedPattern>
          </relocation>
        </relocations>
      </configuration>
    </execution>
  </executions>'
mkdir -p bundled-guava/src/main/resources
cp -p bundled-guava/{LICENSE,NOTICE} bundled-guava/src/main/resources/
cp -p bundled-guava/LICENSE LICENSE-guava

# Gradle publishes implementation dependencies with runtime scope and
# omits compileOnly dependencies and annotation processors.
%pom_xpath_set "pom:dependency/pom:scope[.='runtime']" compile api common core orc parquet data
%pom_change_dep org.slf4j:slf4j-api ::2 api common core orc parquet data
%pom_add_dep com.google.errorprone:error_prone_annotations:any:provided api core
%pom_add_dep com.google.code.findbugs:jsr305:any:provided core data
# Match the Guava exclusion in build.gradle. Otherwise Immutables emits
# references to Hadoop's unrelocated Guava in Iceberg core.
%pom_add_dep org.apache.hadoop:hadoop-common core orc parquet data '
  <exclusions>
    <exclusion><groupId>com.google.guava</groupId><artifactId>guava</artifactId></exclusion>
  </exclusions>'
%pom_add_dep org.apache.commons:commons-lang3 parquet
%pom_add_dep org.apache.iceberg:iceberg-orc:%{version} data
%pom_add_dep org.apache.iceberg:iceberg-parquet:%{version} data
%pom_add_dep org.immutables:value:any:provided core
%pom_add_plugin :maven-compiler-plugin core '
  <configuration>
    <annotationProcessors>
      <annotationProcessor>org.immutables.processor.ProxyProcessor</annotationProcessor>
    </annotationProcessors>
  </configuration>'

# Supply the release tag metadata read by IcebergBuild.
mkdir -p api/src/main/resources
cat > api/src/main/resources/iceberg-build.properties <<'EOF_VERSION'
git.build.version=%{version}
git.tags=%{name}-%{version}
git.commit.id=f40208ae6fb2f33e578c2637d3dea1db18739f31
git.commit.id.abbrev=f40208ae6f
EOF_VERSION

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-guava NOTICE

%changelog
%autochangelog
