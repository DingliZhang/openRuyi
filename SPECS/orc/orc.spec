# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           orc
Version:        2.1.2
Release:        %autorelease
Summary:        Apache ORC columnar storage format Java libraries
License:        Apache-2.0
URL:            https://orc.apache.org/
#!RemoteAsset:  sha256:aedb6128449ad32684f00a4e51e11ce78d060d961d9e37c8c5ccc193913c5f99
Source0:        %{maven_central_mirror}/org/apache/orc/orc-format/1.1.0/orc-format-1.1.0-sources.jar
#!RemoteAsset:  sha256:0651ab01c9de0099be3809f9e8dd6b6262769860c6368fa579a7a56cc5821266
Source1:        %{maven_central_mirror}/org/apache/orc/orc-shims/%{version}/orc-shims-%{version}-sources.jar
#!RemoteAsset:  sha256:1e271f12af04301ce457611e457462f82af6e7e870ba6ec320bde012af81a690
Source2:        %{maven_central_mirror}/org/apache/orc/orc-core/%{version}/orc-core-%{version}-sources.jar
#!RemoteAsset:  sha256:80819299e92e81af6e1ec652e83e921ef466dac2f5f368efd71ff1967e0190b0
Source3:        %{maven_central_mirror}/org/apache/hive/hive-storage-api/2.8.1/hive-storage-api-2.8.1-sources.jar
Source4:        LICENSE
#!RemoteAsset:  sha256:3145161b5c416647fcb18c3e6639fd2a2887c4f8b133a6a2885f06190337e8ef
Source5:        %{maven_central_mirror}/org/apache/orc/orc-tools/%{version}/orc-tools-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  hadoop-client-libs
BuildRequires:  protobuf25-java
BuildRequires:  aircompressor
BuildRequires:  zstd-jni
BuildRequires:  jetbrains-annotations
BuildRequires:  orc-java-deps
BuildRequires:  commons-lang
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.opencsv:opencsv)
BuildRequires:  mvn(commons-cli:commons-cli)

%description
Apache ORC Java libraries built from source. This bootstrap build omits the
optional Brotli codec and Hadoop-native Snappy direct decompression path.
Ordinary Snappy, zlib, LZ4, and Zstandard codecs remain available.

%prep
%autosetup -c -T
install -d orc-format orc-shims orc-core orc-tools hive-storage-api
(cd orc-format && unzip -q %{SOURCE0})
(cd orc-shims && unzip -q %{SOURCE1})
(cd orc-core && unzip -q %{SOURCE2})
(cd orc-tools && unzip -q %{SOURCE5})
(cd hive-storage-api && unzip -q %{SOURCE3})
cp -p %{SOURCE4} LICENSE.txt
# hive-storage-api 2.8.1 is used only as a compile-time source dependency.
# Hive 4 supplies the compatible runtime storage API in the final installation.
rm -f hive-storage-api/org/apache/hadoop/hive/common/AcidMetaDataFile.java
# Brotli requires a native loader closure and is optional in ORC.
rm -f orc-core/org/apache/orc/impl/BrotliCodec.java
python3 - <<'PYORC'
from pathlib import Path
p = Path('orc-core/org/apache/orc/impl/WriterImpl.java')
s = p.read_text()
s = s.replace('      case BROTLI:\n        return new BrotliCodec();',
              '      case BROTLI:\n        throw new IllegalArgumentException("Brotli compression is not supported in this build");')
assert 'new BrotliCodec' not in s
p.write_text(s)
p = Path('orc-shims/org/apache/orc/impl/HadoopShimsCurrent.java')
s = p.read_text()
s = s.replace('import org.apache.hadoop.io.compress.snappy.SnappyDecompressor;\n', '')
s = s.replace('      case SNAPPY:\n        return new SnappyDirectDecompressWrapper(\n            new SnappyDecompressor.SnappyDirectDecompressor());\n', '')
assert 'SnappyDecompressor' not in s
p.write_text(s)
Path('orc-shims/org/apache/orc/impl/SnappyDirectDecompressWrapper.java').unlink()
PYORC

%build
python3 - <<'PYCP'
from pathlib import Path
rules = {
    'HADOOP': 'hadoop-client-api*.jar',
    'PROTOBUF': 'protobuf-java-3.25*.jar',
    'AIRCOMPRESSOR': 'aircompressor*.jar',
    'ZSTD': 'zstd-jni*.jar',
    'ANNOTATIONS': 'annotations*.jar',
    'JODA': 'joda-convert*.jar',
    'THREETEN': 'threeten-extra*.jar',
    'LANG2': 'commons-lang*.jar',
    'LANG3': 'commons-lang3*.jar',
    'SLF4J': 'slf4j-api*.jar',
}
found = {}
for key, pattern in rules.items():
    matches = sorted(p for root in ('/usr/share/java', '/usr/lib/java') for p in Path(root).rglob(pattern))
    if key == 'PROTOBUF':
        matches = [p for p in matches if 'protobuf25' in str(p) or '-3.25.' in p.name]
    if key == 'LANG2':
        matches = [p for p in matches if 'lang3' not in p.name]
    if not matches:
        raise SystemExit(f'missing build jar for {key}: {pattern}')
    found[key] = str(matches[0])
Path('target').mkdir(exist_ok=True)
Path('target/jars.properties').write_text(''.join(f'{k}={v}\n' for k, v in found.items()))
PYCP
. target/jars.properties
install -d target/format-classes target/shim-classes target/storage-classes target/core-classes
find orc-format -name '*.java' | LC_ALL=C sort > target/format-sources
javac --release 8 -encoding UTF-8 -cp "$PROTOBUF" -d target/format-classes @target/format-sources
find hive-storage-api -name '*.java' | LC_ALL=C sort > target/storage-sources
javac --release 11 -encoding UTF-8 -cp "$HADOOP:$SLF4J:$LANG3:$LANG2" -d target/storage-classes @target/storage-sources
find orc-shims -name '*.java' | LC_ALL=C sort > target/shim-sources
javac --release 17 -encoding UTF-8 -cp "$HADOOP:$SLF4J" -d target/shim-classes @target/shim-sources
find orc-core -name '*.java' | LC_ALL=C sort > target/core-sources
javac --release 17 -encoding UTF-8 \
    -cp "target/format-classes:target/shim-classes:target/storage-classes:$HADOOP:$SLF4J:$LANG3:$LANG2:$PROTOBUF:$AIRCOMPRESSOR:$ZSTD:$ANNOTATIONS:$THREETEN:$JODA" \
    -d target/core-classes @target/core-sources
jar --create --file target/orc-format.jar -C target/format-classes .
jar --create --file target/orc-shims.jar -C target/shim-classes .
jar --create --file target/orc-core.jar -C target/core-classes .
install -d target/tools-classes
tools_cp="target/orc-core.jar:target/orc-shims.jar:target/orc-format.jar:target/storage-classes:$HADOOP:$SLF4J:$LANG3:$LANG2:$PROTOBUF:$AIRCOMPRESSOR:$ZSTD:$ANNOTATIONS:$THREETEN:$JODA"
for coordinate in \
    com.google.code.gson:gson \
    com.opencsv:opencsv \
    commons-cli:commons-cli \
    org.apache.commons:commons-lang3 \
    org.apache.commons:commons-text \
    commons-beanutils:commons-beanutils \
    org.apache.commons:commons-collections4 \
    commons-logging:commons-logging \
    commons-collections:commons-collections; do
    tools_cp="$tools_cp:$(xmvn-resolve "$coordinate")"
done
find orc-tools -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/tools-sources
javac --release 17 -encoding UTF-8 -cp "$tools_cp" -d target/tools-classes @target/tools-sources
cp -p orc-tools/META-INF/LICENSE orc-tools/META-INF/NOTICE target/tools-classes/ 2>/dev/null || true
jar --create --file target/orc-tools.jar -C target/tools-classes .
cat > orc-format.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.orc</groupId><artifactId>orc-format</artifactId><version>1.1.0</version><packaging>jar</packaging><dependencies><dependency><groupId>com.google.protobuf</groupId><artifactId>protobuf-java</artifactId><version>3.25.5</version></dependency></dependencies></project>
POM
cat > orc-shims.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.orc</groupId><artifactId>orc-shims</artifactId><version>2.1.2</version><packaging>jar</packaging><dependencies><dependency><groupId>org.apache.hadoop</groupId><artifactId>hadoop-client-api</artifactId><version>3.5.0</version></dependency><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency></dependencies></project>
POM
cat > orc-tools.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.orc</groupId><artifactId>orc-tools</artifactId><version>2.1.2</version><packaging>jar</packaging><dependencies><dependency><groupId>org.apache.orc</groupId><artifactId>orc-core</artifactId><version>2.1.2</version></dependency><dependency><groupId>org.apache.orc</groupId><artifactId>orc-shims</artifactId><version>2.1.2</version></dependency><dependency><groupId>org.apache.orc</groupId><artifactId>orc-format</artifactId><version>1.1.0</version></dependency><dependency><groupId>com.google.code.gson</groupId><artifactId>gson</artifactId><version>2.9.0</version></dependency><dependency><groupId>com.opencsv</groupId><artifactId>opencsv</artifactId><version>5.9</version></dependency><dependency><groupId>commons-cli</groupId><artifactId>commons-cli</artifactId><version>1.10.0</version></dependency><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency></dependencies></project>
POM
cat > orc-core.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.orc</groupId><artifactId>orc-core</artifactId><version>2.1.2</version><packaging>jar</packaging><dependencies><dependency><groupId>org.apache.orc</groupId><artifactId>orc-format</artifactId><version>1.1.0</version></dependency><dependency><groupId>org.apache.orc</groupId><artifactId>orc-shims</artifactId><version>2.1.2</version></dependency><dependency><groupId>org.threeten</groupId><artifactId>threeten-extra</artifactId><version>1.8.0</version></dependency><dependency><groupId>io.airlift</groupId><artifactId>aircompressor</artifactId><version>0.27</version></dependency><dependency><groupId>com.github.luben</groupId><artifactId>zstd-jni</artifactId><version>1.5.7-6</version></dependency></dependencies></project>
POM
%mvn_artifact orc-format.pom target/orc-format.jar
%mvn_artifact orc-shims.pom target/orc-shims.jar
%mvn_artifact orc-core.pom target/orc-core.jar
%mvn_artifact orc-tools.pom target/orc-tools.jar

%install
%mvn_install

%check
jar tf target/orc-format.jar | grep -Fx 'org/apache/orc/OrcProto.class'
jar tf target/orc-shims.jar | grep -Fx 'org/apache/orc/impl/HadoopShimsCurrent.class'
jar tf target/orc-core.jar | grep -Fx 'org/apache/orc/Reader.class'
jar tf target/orc-tools.jar | grep -Fx 'org/apache/orc/tools/FileDump.class'
! jar tf target/orc-core.jar | grep -q 'BrotliCodec'

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
