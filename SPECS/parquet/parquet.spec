# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           parquet
Version:        1.15.2
Release:        %autorelease
Summary:        Apache Parquet Java columnar storage libraries
License:        Apache-2.0
URL:            https://parquet.apache.org/
#!RemoteAsset:  sha256:4b78b89a0acfc6892f22aaf6d2a88291b4a924363230a4c1d1c0f931cae9a122
Source0:        %{maven_central_mirror}/org/apache/parquet/parquet-format-structures/%{version}/parquet-format-structures-%{version}-sources.jar
#!RemoteAsset:  sha256:e602cfcb018908a505b5d667477a36a9920de67c44112fa3c61c0f398d31bf2d
Source1:        %{maven_central_mirror}/org/apache/parquet/parquet-common/%{version}/parquet-common-%{version}-sources.jar
#!RemoteAsset:  sha256:3773ee8c3945fe7d4bc3085c8a3492b0cc62d5971c2e3069da4165ce75d55c23
Source2:        %{maven_central_mirror}/org/apache/parquet/parquet-encoding/%{version}/parquet-encoding-%{version}-sources.jar
#!RemoteAsset:  sha256:0a5e99339652ba5760c79c6491fb655354624f92b575b370644efcde96a15b45
Source3:        %{maven_central_mirror}/org/apache/parquet/parquet-column/%{version}/parquet-column-%{version}-sources.jar
#!RemoteAsset:  sha256:bc854d944adb8cccf649097caa3a6436b0ee07abb45356d275f367190b4d8cec
Source4:        %{maven_central_mirror}/org/apache/parquet/parquet-hadoop/%{version}/parquet-hadoop-%{version}-sources.jar
#!RemoteAsset:  sha256:6032f491e42d991b7f8f5cc77c4b8967142d4388355f683cce3853cc27c7f1a4
Source5:        %{maven_central_mirror}/org/apache/parquet/parquet-avro/%{version}/parquet-avro-%{version}-sources.jar
Source100:      LICENSE-Apache-2.0
Source101:      XxHash.java
Source102:      SnappyCompressor.java
Source103:      SnappyDecompressor.java
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  hadoop-client-libs
BuildRequires:  aircompressor
BuildRequires:  avro
BuildRequires:  fastutil
BuildRequires:  zstd-jni
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Apache Parquet Java libraries built from source. The bootstrap build keeps
the ordinary Hadoop compression codec path. The optional direct-memory codec
factory optimization is disabled because it depends on legacy commons-pool
and xerial-snappy. Snappy compression itself is retained through the pure
Java implementation in aircompressor. Bloom-filter XXH64 is implemented in
pure Java because zero-allocation-hashing requires unsupported unsafe JVM
interfaces on JDK 25.

%prep
%autosetup -c -T
for spec in \
    'format %{SOURCE0}' 'common %{SOURCE1}' 'encoding %{SOURCE2}' \
    'column %{SOURCE3}' 'hadoop %{SOURCE4}' 'avro %{SOURCE5}'; do
    set -- $spec
    install -d "$1"
    (cd "$1" && unzip -q "$2")
done
cp -p %{SOURCE100} LICENSE-Apache-2.0
cp -p %{SOURCE101} column/org/apache/parquet/column/values/bloomfilter/XxHash.java
cp -p %{SOURCE102} hadoop/org/apache/parquet/hadoop/codec/SnappyCompressor.java
cp -p %{SOURCE103} hadoop/org/apache/parquet/hadoop/codec/SnappyDecompressor.java
rm -f hadoop/org/apache/parquet/hadoop/DirectCodecFactory.java
python3 - <<'PYPARQUET'
from pathlib import Path
p = Path('hadoop/org/apache/parquet/hadoop/CodecFactory.java')
s = p.read_text()
old = 'return new DirectCodecFactory(config, allocator, pageSize);'
assert old in s
s = s.replace(old, 'return new CodecFactory(config, pageSize);')
p.write_text(s)
PYPARQUET

%build
python3 - <<'PYCP'
from pathlib import Path
rules = {
    'HADOOP': 'hadoop-client-api*.jar',
    'FASTUTIL': 'fastutil*.jar',
    'AIRCOMPRESSOR': 'aircompressor*.jar',
    'ZSTD': 'zstd-jni*.jar',
    'AVRO': 'avro-1*.jar',
    'THRIFT': 'libthrift*.jar',
    'SLF4J': 'slf4j-api*.jar',
    'JACKSON_ANN': 'jackson-annotations*.jar',
    'JACKSON_CORE': 'jackson-core*.jar',
    'JACKSON_DB': 'jackson-databind*.jar',
}
found = {}
for key, pattern in rules.items():
    matches = sorted(p for root in ('/usr/share/java', '/usr/lib/java') for p in Path(root).rglob(pattern))
    if key == 'AVRO':
        matches = [p for p in matches if 'avro' == p.parent.name or p.name.startswith('avro-1')]
    if not matches:
        raise SystemExit(f'missing build jar for {key}: {pattern}')
    found[key] = str(matches[0])
Path('target').mkdir(exist_ok=True)
Path('target/jars.properties').write_text(''.join(f'{k}={v}\n' for k, v in found.items()))
PYCP
. target/jars.properties
compile() {
    name=$1
    classpath=$2
    install -d "target/$name-classes"
    find "$name" -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > "target/$name-sources"
    javac --release 8 -encoding UTF-8 -cp "$classpath" -d "target/$name-classes" @"target/$name-sources"
    jar --create --file "target/parquet-$name.jar" -C "target/$name-classes" .
}
compile format "$THRIFT:$SLF4J"
compile common "target/parquet-format.jar:$THRIFT:$SLF4J"
compile encoding "target/parquet-format.jar:target/parquet-common.jar:$THRIFT:$SLF4J"
compile column "target/parquet-format.jar:target/parquet-common.jar:target/parquet-encoding.jar:$FASTUTIL:$THRIFT:$SLF4J"
compile hadoop "target/parquet-format.jar:target/parquet-common.jar:target/parquet-encoding.jar:target/parquet-column.jar:$FASTUTIL:$HADOOP:$THRIFT:$SLF4J:$ZSTD:$AIRCOMPRESSOR:$JACKSON_ANN:$JACKSON_CORE:$JACKSON_DB"
compile avro "target/parquet-format.jar:target/parquet-common.jar:target/parquet-encoding.jar:target/parquet-column.jar:target/parquet-hadoop.jar:$FASTUTIL:$HADOOP:$THRIFT:$SLF4J:$AVRO:$JACKSON_ANN:$JACKSON_CORE:$JACKSON_DB"

%install
python3 - <<'PYPOMS'
from pathlib import Path
version = '%{version}'
deps = {
    'format': [('org.apache.thrift', 'libthrift', '0.22.0')],
    'common': [('org.apache.parquet', 'parquet-format-structures', version)],
    'encoding': [('org.apache.parquet', 'parquet-common', version)],
    'column': [('org.apache.parquet', 'parquet-encoding', version), ('it.unimi.dsi', 'fastutil', '8.5.13')],
    'hadoop': [('org.apache.parquet', 'parquet-column', version), ('org.apache.hadoop', 'hadoop-client-api', '3.5.0'), ('io.airlift', 'aircompressor', '0.27'), ('com.github.luben', 'zstd-jni', '1.5.7-6')],
    'avro': [('org.apache.parquet', 'parquet-hadoop', version), ('org.apache.avro', 'avro', '1.11.4')],
}
artifacts = {'format': 'parquet-format-structures'}
for module in deps:
    artifact = artifacts.get(module, 'parquet-' + module)
    depxml = ''.join(
        f'<dependency><groupId>{g}</groupId><artifactId>{a}</artifactId><version>{v}</version></dependency>'
        for g, a, v in deps[module])
    pom = (f'<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion>'
           f'<groupId>org.apache.parquet</groupId><artifactId>{artifact}</artifactId>'
           f'<version>{version}</version><packaging>jar</packaging><dependencies>{depxml}</dependencies></project>')
    Path(f'{module}.pom').write_text(pom)
PYPOMS
%mvn_artifact format.pom target/parquet-format.jar
%mvn_artifact common.pom target/parquet-common.jar
%mvn_artifact encoding.pom target/parquet-encoding.jar
%mvn_artifact column.pom target/parquet-column.jar
%mvn_artifact hadoop.pom target/parquet-hadoop.jar
%mvn_artifact avro.pom target/parquet-avro.jar
%mvn_install

%check
jar tf target/parquet-format.jar | grep -q '^org/apache/parquet/format/'
jar tf target/parquet-common.jar | grep -Fx 'org/apache/parquet/ParquetRuntimeException.class'
jar tf target/parquet-encoding.jar | grep -q '^org/apache/parquet/column/values/bitpacking/'
jar tf target/parquet-column.jar | grep -Fx 'org/apache/parquet/column/values/bloomfilter/XxHash.class'
jar tf target/parquet-hadoop.jar | grep -Fx 'org/apache/parquet/hadoop/ParquetFileWriter.class'
jar tf target/parquet-hadoop.jar | grep -Fx 'org/apache/parquet/hadoop/codec/SnappyCodec.class'
jar tf target/parquet-avro.jar | grep -Fx 'org/apache/parquet/avro/AvroParquetWriter.class'

%files -f .mfiles
%license LICENSE-Apache-2.0

%changelog
%autochangelog
