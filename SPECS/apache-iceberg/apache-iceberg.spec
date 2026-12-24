# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-iceberg
Version:        1.10.2
Release:        %autorelease
Summary:        Table format for large analytic data sets
License:        Apache-2.0 AND CC0-1.0
URL:            https://iceberg.apache.org/
VCS:            git:https://github.com/apache/iceberg.git
#!RemoteAsset:  sha256:5cc9a21fe2d6e13890b851f1fa4d97a018588f14279a5da3aeceef452d4e2fd2
Source0:        https://codeload.github.com/apache/iceberg/tar.gz/refs/tags/%{name}-%{version}#/iceberg-%{version}.tar.gz
#!RemoteAsset:  sha256:847c5ef09807dd93e7bd19a1f91a19b77283de42a02c033ae7ef3d0750cfa635
Source1:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-bundled-guava/%{version}/iceberg-bundled-guava-%{version}.pom
#!RemoteAsset:  sha256:c07b16a2c196dd445387f0e4ee7b4b993bc5f35cb511986d96172ff6e4c70667
Source2:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-api/%{version}/iceberg-api-%{version}.pom
#!RemoteAsset:  sha256:275841a3748c2706b596575e78bb02321198a5fe74e41ab41ee3527123b18d9d
Source3:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-common/%{version}/iceberg-common-%{version}.pom
#!RemoteAsset:  sha256:310b278dba5c59565ab72907e1d294f18e2562902f68bbdb0cdb4d373b080961
Source4:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-core/%{version}/iceberg-core-%{version}.pom
#!RemoteAsset:  sha256:2c2db98d07928d5c71853cc382afe7fc4fb5f01d0d9dc886951e3c681f24b9a2
Source5:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-orc/%{version}/iceberg-orc-%{version}.pom
#!RemoteAsset:  sha256:fd2dc821301fe0e8a3eda463d87a63686341531da51815fe62f3a6fa0c704ad2
Source6:        https://maven.aliyun.com/repository/central/org/apache/iceberg/iceberg-parquet/%{version}/iceberg-parquet-%{version}.pom
#!RemoteAsset:  sha256:e85761f73b56b1d02f9155fa4664f8e6d6039ff9f95440cd832e8f992583bf3a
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
Provides:       bundled(guava)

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

# Keep Queues in the minimized JAR. Partition stats and BaseCommitService
# use it directly, but Guava 33.8 no longer pulls it in via the other classes.
sed -i '/^    Ordering\.class\.getName();$/a\    com.google.common.collect.Queues.class.getName();' \
    bundled-guava/src/main/java/org/apache/iceberg/GuavaClasses.java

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
git.commit.id=57396d628cb9f92e121f9c2919398475393f0a3a
git.commit.id.abbrev=57396d628c
EOF_VERSION

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-guava NOTICE

%changelog
%autochangelog
