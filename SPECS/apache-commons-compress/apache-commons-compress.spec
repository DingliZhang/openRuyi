# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           apache-commons-compress
Version:        1.28.0
Release:        %autorelease
Summary:        Apache Commons Compress compression library
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-compress/
VCS:            git:https://github.com/apache/commons-compress.git
#!RemoteAsset:  sha256:6de9de4559f12bba6d41789c72f6a2a424514f2d2a3f7f49e2a3c52414db9632
Source0:        %{maven_central_mirror}/org/apache/commons/commons-compress/%{version}/commons-compress-%{version}-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(com.github.luben:zstd-jni)
%description
Apache Commons Compress provides compression stream implementations. This
bootstrap build contains the core stream interfaces plus the bzip2 and
Zstandard codecs needed by Apache Flink. Other archive formats and optional
compression backends are outside this bootstrap package.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE.txt LICENSE.txt
cp -p META-INF/NOTICE.txt NOTICE.txt
cat > commons-compress.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.commons</groupId><artifactId>commons-compress</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>commons-io</groupId><artifactId>commons-io</artifactId><version>2.20.0</version></dependency><dependency><groupId>com.github.luben</groupId><artifactId>zstd-jni</artifactId><version>1.5.7-6</version></dependency></dependencies></project>
POM
%build
install -d target/classes
cat > sources <<'SRCS'
org/apache/commons/compress/CompressFilterOutputStream.java
org/apache/commons/compress/compressors/CompressorInputStream.java
org/apache/commons/compress/compressors/CompressorOutputStream.java
org/apache/commons/compress/compressors/FileNameUtil.java
org/apache/commons/compress/utils/BitInputStream.java
org/apache/commons/compress/utils/InputStreamStatistics.java
org/apache/commons/compress/utils/OsgiUtils.java
SRCS
find org/apache/commons/compress/compressors/bzip2 org/apache/commons/compress/compressors/zstandard -type f -name '*.java' ! -name 'package-info.java' | LC_ALL=C sort >> sources
IO_JAR=$(find /usr/share/java /usr/lib/java -name 'commons-io*.jar' 2>/dev/null | LC_ALL=C sort | head -1)
LANG_JAR=$(find /usr/share/java /usr/lib/java -name 'commons-lang3*.jar' 2>/dev/null | LC_ALL=C sort | head -1)
ZSTD_JAR=$(find /usr/share/java /usr/lib/java -path '*zstd-jni/zstd-jni.jar' 2>/dev/null | LC_ALL=C sort | head -1)
javac --release 11 -encoding UTF-8 -cp "$IO_JAR:$LANG_JAR:$ZSTD_JAR" -d target/classes @sources
jar --create --file target/commons-compress.jar -C target/classes .
%mvn_artifact commons-compress.pom target/commons-compress.jar
%install
%mvn_install
%check
jar tf target/commons-compress.jar | grep -Fx 'org/apache/commons/compress/compressors/zstandard/ZstdCompressorInputStream.class'
jar tf target/commons-compress.jar | grep -Fx 'org/apache/commons/compress/compressors/bzip2/BZip2CompressorInputStream.class'
! jar tf target/commons-compress.jar | grep -q 'archivers/tar'
%files -f .mfiles
%doc NOTICE.txt
%license LICENSE.txt
%changelog
%autochangelog
