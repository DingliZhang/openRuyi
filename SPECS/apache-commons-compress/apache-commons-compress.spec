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
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.tukaani:xz)
%description
Apache Commons Compress provides compression stream implementations. This
bootstrap build contains the core archive formats and codecs needed by XMvn
and Apache Flink. Brotli, LZ4, and Snappy compression backends are outside
this bootstrap package because their native Java dependencies are not yet
packaged.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE.txt LICENSE.txt
cp -p META-INF/NOTICE.txt NOTICE.txt
cat > commons-compress.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.commons</groupId><artifactId>commons-compress</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>commons-io</groupId><artifactId>commons-io</artifactId><version>2.20.0</version></dependency><dependency><groupId>org.apache.commons</groupId><artifactId>commons-lang3</artifactId><version>3.19.0</version></dependency><dependency><groupId>org.ow2.asm</groupId><artifactId>asm</artifactId><version>9.9.1</version></dependency><dependency><groupId>org.tukaani</groupId><artifactId>xz</artifactId><version>1.12</version></dependency><dependency><groupId>com.github.luben</groupId><artifactId>zstd-jni</artifactId><version>1.5.7-6</version></dependency></dependencies></project>
POM
python3 - <<'PYCODEC'
import re
p = 'org/apache/commons/compress/compressors/CompressorStreamFactory.java'
s = open(p).read()
s = re.sub(r'import org\.apache\.commons\.compress\.compressors\.(?:brotli|lz4|snappy)\.[^\n]+\n', '', s)
for name in ['SNAPPY_FRAMED', 'LZ4_FRAMED']:
    pattern = r'\n        if \(compressorNames\.contains\(' + name + r'\) && [^\n]+\) \{\n(?:.|\n)*?\n        \}'
    s = re.sub(pattern, '', s, count=1)
for name in ['BROTLI', 'SNAPPY_RAW', 'SNAPPY_FRAMED', 'LZ4_BLOCK', 'LZ4_FRAMED']:
    pattern = r'\n            if \(' + name + r'\.equalsIgnoreCase\(name\)\) \{\n(?:.|\n)*?\n            \}'
    s = re.sub(pattern, '', s)
open(p, 'w').write(s)
PYCODEC

%build
install -d target/classes
find org/apache/commons/compress -type f -name '*.java' \
    ! -name 'package-info.java' \
    ! -path '*/compressors/brotli/*' \
    ! -path '*/compressors/lz4/*' \
    ! -path '*/compressors/snappy/*' \
    -print | LC_ALL=C sort > sources
IO_JAR=$(find /usr/share/java /usr/lib/java -name 'commons-io*.jar' 2>/dev/null | LC_ALL=C sort | head -1)
LANG_JAR=$(find /usr/share/java /usr/lib/java -name 'commons-lang3*.jar' 2>/dev/null | LC_ALL=C sort | head -1)
ZSTD_JAR=$(find /usr/share/java /usr/lib/java -path '*zstd-jni/zstd-jni.jar' 2>/dev/null | LC_ALL=C sort | head -1)
XZ_JAR=$(find /usr/share/java /usr/lib/java -name 'xz*.jar' 2>/dev/null | LC_ALL=C sort | head -1)
ASM_JAR=$(for cand in /usr/share/java/asm.jar /usr/share/java/asm-9*.jar /usr/share/java/objectweb-asm/asm.jar; do if [ -f "$cand" ]; then echo "$cand"; break; fi; done)
javac --release 11 -encoding UTF-8 -cp "$IO_JAR:$LANG_JAR:$ZSTD_JAR:$XZ_JAR:$ASM_JAR" -d target/classes @sources
jar --create --file target/commons-compress.jar -C target/classes .
%install
install -Dpm0644 target/commons-compress.jar %{buildroot}/usr/share/java/apache-commons-compress/commons-compress.jar
install -Dpm0644 commons-compress.pom %{buildroot}/usr/share/maven-poms/apache-commons-compress/commons-compress.pom
install -d %{buildroot}/usr/share/maven-metadata
cat > %{buildroot}/usr/share/maven-metadata/apache-commons-compress.xml <<'XML'
<?xml version="1.0" encoding="UTF-8"?>
<metadata xmlns="http://fedorahosted.org/xmvn/METADATA/3.2.0">
  <artifacts>
    <artifact>
      <groupId>org.apache.commons</groupId>
      <artifactId>commons-compress</artifactId>
      <extension>pom</extension>
      <version>%{version}</version>
      <path>/usr/share/maven-poms/apache-commons-compress/commons-compress.pom</path>
    </artifact>
    <artifact>
      <groupId>org.apache.commons</groupId>
      <artifactId>commons-compress</artifactId>
      <version>%{version}</version>
      <path>/usr/share/java/apache-commons-compress/commons-compress.jar</path>
    </artifact>
  </artifacts>
</metadata>
XML
%check
jar tf target/commons-compress.jar | grep -Fx 'org/apache/commons/compress/compressors/zstandard/ZstdCompressorInputStream.class'
jar tf target/commons-compress.jar | grep -Fx 'org/apache/commons/compress/compressors/bzip2/BZip2CompressorInputStream.class'
jar tf target/commons-compress.jar | grep -Fx 'org/apache/commons/compress/archivers/zip/ZipArchiveOutputStream.class'
%files
/usr/share/java/apache-commons-compress/
/usr/share/maven-poms/apache-commons-compress/
/usr/share/maven-metadata/apache-commons-compress.xml
%doc NOTICE.txt
%license LICENSE.txt
%changelog
%autochangelog
