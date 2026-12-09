# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
Name:           zookeeper
Version:        3.8.6
Release:        %autorelease
Summary:        Apache ZooKeeper server and Java client
License:        Apache-2.0
URL:            https://zookeeper.apache.org/
VCS:            git:https://github.com/apache/zookeeper.git
#!RemoteAsset:  sha256:2585108ba597b558b529791f499b0640ffeb00dd39ad464e9e75961e00e809d9
Source0:        https://archive.apache.org/dist/zookeeper/zookeeper-%{version}/apache-zookeeper-%{version}.tar.gz
#!RemoteAsset:  sha256:65430dfb75fcc93f7ac7a9ae120785c8b60e63857d9c8bf0f62d2ad472a52e36
Source1:        https://maven.aliyun.com/repository/central/org/apache/zookeeper/zookeeper-jute/%{version}/zookeeper-jute-%{version}-sources.jar
Source2:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.netty:netty-all)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.yetus:audience-annotations) = 0.15.1
BuildRequires:  mvn(org.eclipse.jetty:jetty-client) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-http) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-io) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-security) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-server) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-util) = 9.4.58.v20250814
BuildRequires:  mvn(org.jline:jline)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%description
Apache ZooKeeper server and Java client. Optional Snappy snapshot compression
is omitted; gzip and checked snapshot streams remain available.
%prep
%autosetup -n apache-zookeeper-%{version}
cp -p %{SOURCE1} zookeeper-jute-sources.jar
cp -p %{SOURCE2} LICENSE
mkdir parser-src
(cd parser-src && unzip -q ../zookeeper-jute-sources.jar 'org/apache/jute/compiler/generated/*.java')
cp -a parser-src/org/apache/jute/compiler/generated/*.java zookeeper-jute/src/main/java/org/apache/jute/compiler/generated/
python3 - <<'PATCH'
import os
# Process the upstream filtered version template.
p = 'zookeeper-server/src/main/java-filtered/org/apache/zookeeper/version/Info.java'
s = open(p).read()
for key, value in {
    '${parsedVersion.majorVersion}': '3',
    '${parsedVersion.minorVersion}': '8',
    '${parsedVersion.incrementalVersion}': '6',
    '${parsedVersion.qualifier}': '',
    '${mvngit.commit.id}': '',
    '${build.time}': '2025-01-01T00:00:00Z',
}.items():
    s = s.replace(key, value)
target = 'zookeeper-server/src/main/java/org/apache/zookeeper/version'
os.makedirs(target, exist_ok=True)
open(os.path.join(target, 'Info.java'), 'w').write(s)
# JDK 25 no longer carries this small legacy annotation.
os.makedirs('zookeeper-server/src/main/java/javax/annotation', exist_ok=True)
open('zookeeper-server/src/main/java/javax/annotation/Nullable.java', 'w').write('package javax.annotation; public @interface Nullable {}\n')
# Omit optional Snappy compression; gzip and checked streams remain supported.
p = 'zookeeper-server/src/main/java/org/apache/zookeeper/server/persistence/SnapStream.java'
s = open(p).read()
for line in ('import org.xerial.snappy.SnappyInputStream;\n', 'import org.xerial.snappy.SnappyOutputStream;\n', 'import org.xerial.snappy.SnappyCodec;\n'):
    s = s.replace(line, '')
s = s.replace('is = new SnappyInputStream(fis);', 'throw new UnsupportedOperationException("Snappy snapshot compression is not included in this build");')
s = s.replace('os = new SnappyOutputStream(fos);', 'throw new UnsupportedOperationException("Snappy snapshot compression is not included in this build");')
start = s.index('    private static boolean isValidSnappyStream(File f) throws IOException {')
end = s.index('\n    }\n', start) + len('\n    }\n')
s = s[:start] + '    private static boolean isValidSnappyStream(File f) {\n        return false;\n    }\n' + s[end:]
s = s.replace('this build");\n                    break;', 'this build");').replace('this build");\n            break;', 'this build");')
open(p, 'w').write(s)
PATCH
cat > zookeeper-jute.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.zookeeper</groupId><artifactId>zookeeper-jute</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.apache.yetus</groupId><artifactId>audience-annotations</artifactId><version>0.15.1</version></dependency></dependencies></project>
POM
cat > zookeeper.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.zookeeper</groupId><artifactId>zookeeper</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.apache.zookeeper</groupId><artifactId>zookeeper-jute</artifactId><version>%{version}</version></dependency><dependency><groupId>org.apache.yetus</groupId><artifactId>audience-annotations</artifactId><version>0.15.1</version></dependency><dependency><groupId>io.netty</groupId><artifactId>netty-handler</artifactId><version>4.2.7.Final</version></dependency><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency><dependency><groupId>commons-io</groupId><artifactId>commons-io</artifactId><version>2.15.1</version></dependency></dependencies></project>
POM
%build
aud=$(xmvn-resolve org.apache.yetus:audience-annotations:0.15.1)
install -d target/jute-classes target/generated target/classes
find zookeeper-jute/src/main/java -type f -name '*.java' -print | LC_ALL=C sort > target/jute-sources
javac --release 11 -encoding UTF-8 -cp "$aud" -d target/jute-classes @target/jute-sources
cp zookeeper-jute/src/main/resources/zookeeper.jute target/
(cd target/generated && java -cp "../jute-classes:$aud" org.apache.jute.compiler.generated.Rcc --language java ../zookeeper.jute)
cp_dep() { xmvn-resolve "$1" 2>/dev/null || true; }
cp="$(echo $(cp_dep com.github.spotbugs:spotbugs-annotations) $(cp_dep commons-cli:commons-cli) $(cp_dep commons-io:commons-io) $(cp_dep io.dropwizard.metrics:metrics-core) $(cp_dep io.netty:netty-all) $(cp_dep javax.servlet:javax.servlet-api) $(cp_dep org.eclipse.jetty:jetty-server:9.4.58.v20250814) $(cp_dep org.eclipse.jetty:jetty-servlet:9.4.58.v20250814) $(cp_dep org.eclipse.jetty:jetty-client:9.4.58.v20250814) $(cp_dep org.eclipse.jetty:jetty-security:9.4.58.v20250814) $(cp_dep org.eclipse.jetty:jetty-http:9.4.58.v20250814) $(cp_dep org.eclipse.jetty:jetty-io:9.4.58.v20250814) $(cp_dep org.eclipse.jetty:jetty-util:9.4.58.v20250814) $(cp_dep com.fasterxml.jackson.core:jackson-annotations) $(cp_dep com.fasterxml.jackson.core:jackson-core) $(cp_dep com.fasterxml.jackson.core:jackson-databind) $(cp_dep org.jline:jline) $(cp_dep org.slf4j:slf4j-api) | tr ' ' ':')"
cp="$cp:$aud:target/jute-classes"
cp -a zookeeper-server/src/main/java/. target/server-src
cp -a target/generated/org target/server-src/
find target/server-src -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/server-sources
javac --release 11 -encoding UTF-8 -cp "$cp" -d target/classes @target/server-sources
jar --create --file target/zookeeper-jute.jar -C target/jute-classes .
jar --create --file target/zookeeper.jar -C target/classes .
%mvn_artifact zookeeper-jute.pom target/zookeeper-jute.jar
%mvn_artifact zookeeper.pom target/zookeeper.jar
%install
%mvn_install
%check
jar tf target/zookeeper-jute.jar | grep -Fx 'org/apache/jute/Record.class'
jar tf target/zookeeper.jar | grep -Fx 'org/apache/zookeeper/ZooKeeper.class'
jar tf target/zookeeper.jar | grep -Fx 'org/apache/zookeeper/server/quorum/QuorumPeerMain.class'
jar tf target/zookeeper.jar | grep -Fx 'org/apache/zookeeper/data/Stat.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
