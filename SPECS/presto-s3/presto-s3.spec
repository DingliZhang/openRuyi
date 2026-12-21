# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           presto-s3
Version:        0.300
Release:        %autorelease
Summary:        Presto S3 filesystem for Hadoop
License:        Apache-2.0
URL:            https://github.com/prestodb/presto
VCS:            git:https://github.com/prestodb/presto.git
#!RemoteAsset:  sha256:85157767d79bd3df28dfb5e846e09e73128699e6c03448320a5aa79ef4629d0d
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
BuildRequires:  mvn(com.facebook.airlift:units)
BuildRequires:  mvn(com.facebook.airlift.drift:drift-api)
BuildRequires:  mvn(com.facebook.presto.hadoop:hadoop-apache)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(io.airlift:slice)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.openjdk.jol:jol-core)
BuildRequires:  mvn(org.weakref:jmxutils)

%description
The S3 filesystem from the Presto Hive connector exposes Amazon S3
through the Hadoop filesystem interface. It is packaged with the s3
classifier for applications embedding the filesystem, such as Flink.

%prep
%autosetup -n presto-%{version}
# The connector exposes the Presto SPI through HiveFileContext. Include
# the common and SPI artifacts, keeping the SQL engine out of this reactor.
rm -f .mvn/extensions.xml .mvn/maven.config .mvn/jvm.config
for part in presto-common presto-spi; do
    %pom_remove_parent "$part"
    %pom_xpath_inject pom:project '<groupId>com.facebook.presto</groupId><version>%{version}</version>' "$part"
    %pom_xpath_remove "pom:dependency[pom:scope='test']" "$part"
    %pom_xpath_inject "pom:dependency[not(pom:version)]" '<version>any</version>' "$part"
    %pom_change_dep jakarta.annotation:jakarta.annotation-api ::3 "$part"
    # The packaged JOL returns long for instanceSize().
    find "$part/src/main/java" -name '*.java' -exec sed -E -i \
        's/(int [A-Z_]+ = )(ClassLayout[.]parseClass[(][^;]+[)][.]instanceSize[(][)])/\1Math.toIntExact(\2)/g' {} +
done
%pom_change_dep com.facebook.presto:presto-common ::%{version} presto-spi
mkdir hive-s3
sed 's/@VERSION@/%{version}/' %{SOURCE1} > hive-s3/pom.xml
out=hive-s3/src/main/java/com/facebook/presto
mkdir -p "$out"/hive/{filesystem,aws,s3}
hive=presto-hdfs-core/src/main/java/com/facebook/presto/hive
cp -p "$hive"/{BlockLocation,CacheQuota,HiveFileContext,HiveFileInfo}.java "$out/hive/"
cp -p "$hive"/filesystem/ExtendedFileSystem.java "$out/hive/filesystem/"
hive=presto-hive-metastore/src/main/java/com/facebook/presto/hive
cp -p "$hive"/RetryDriver.java "$out/hive/"
cp -p "$hive"/aws/AbstractSdkMetricsCollector.java "$out/hive/aws/"
s3=presto-hive/src/main/java/com/facebook/presto/hive/s3
cp -p "$s3"/{HiveS3Config,S3ConfigurationUpdater,S3FileSystemType}.java "$out/hive/s3/"
cp -p "$s3"/PrestoS3{AclType,ConfigurationUpdater,FileSystem,FileSystemMetricCollector,FileSystemStats,SignerType,SseType,StorageClass}.java "$out/hive/s3/"

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.facebook.presto</groupId>
  <artifactId>presto-s3-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>presto-common</module>
    <module>presto-spi</module>
    <module>hive-s3</module>
  </modules>
</project>
EOF
%mvn_package :presto-s3-reactor __noinstall
%mvn_package :presto-hive:jar:s3: __default

%files -f .mfiles
%doc README.md
%license LICENSE NOTICES

%changelog
%autochangelog
