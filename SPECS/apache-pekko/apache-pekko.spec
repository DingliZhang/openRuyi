# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           apache-pekko
Version:        1.4.0
Release:        %autorelease
Summary:        Apache Pekko actor runtime
License:        Apache-2.0
URL:            https://pekko.apache.org/
VCS:            git:https://github.com/apache/pekko.git
#!RemoteAsset:  sha256:78eb2ce4ed69ad715f18d7578e029e9b1d52c226904808c02bc9bce599ec11a2
Source0:        %{maven_central_mirror}/org/apache/pekko/pekko-actor_2.12/%{version}/pekko-actor_2.12-%{version}-sources.jar
#!RemoteAsset:  sha256:1cb13ab4f4c42d7abd23fc0af7d64148a5dc89cd539160eaca06bf22639e7322
Source1:        %{maven_central_mirror}/org/apache/pekko/pekko-slf4j_2.12/%{version}/pekko-slf4j_2.12-%{version}-sources.jar
#!RemoteAsset:  sha256:9a57cc855ef79c0da30820d62d98473be12a4b33a6b01fc57a40222d5c1877d6
Source2:        %{maven_central_mirror}/org/apache/pekko/pekko-stream_2.12/%{version}/pekko-stream_2.12-%{version}-sources.jar
#!RemoteAsset:  sha256:50a1a5fda87615743a6ea677656cd002d72237ee1d6f4e14af7a2a08f4536523
Source3:        %{maven_central_mirror}/org/apache/pekko/pekko-pki_2.12/%{version}/pekko-pki_2.12-%{version}-sources.jar
#!RemoteAsset:  sha256:8f1797c42d89649470526f22cf217d006f1cff64bfc255592630727b3ae07125
Source4:        %{maven_central_mirror}/org/apache/pekko/pekko-remote_2.12/%{version}/pekko-remote_2.12-%{version}-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.hierynomus:asn-one) = 0.6.0
BuildRequires:  mvn(com.typesafe:config) = 1.4.5
BuildRequires:  mvn(com.typesafe:ssl-config-core_2.12) = 0.7.1
BuildRequires:  mvn(io.netty:netty-all) = 4.2.7.Final
BuildRequires:  mvn(org.agrona:agrona) = 1.22.0
BuildRequires:  mvn(org.apache.pekko:pekko-protobuf-v3_2.12) = 1.4.0
BuildRequires:  mvn(org.reactivestreams:reactive-streams) = 1.0.4
BuildRequires:  mvn(org.scala-lang.modules:scala-java8-compat_2.12) = 1.0.2
BuildRequires:  mvn(org.scala-lang.modules:scala-xml_2.12)
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.12.21)
BuildRequires:  mvn(org.scala-lang:scala-library:2.12.21)
BuildRequires:  mvn(org.scala-lang:scala-reflect:2.12.21)
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
%description
Apache Pekko actor runtime, streams, PKI support, SLF4J integration, and the
classic Netty remote transport needed by Apache Flink. The Aeron UDP transport
is omitted because Flink explicitly disables Pekko Artery and configures the
classic Netty transport; selecting Aeron UDP at runtime fails with an explicit
UnsupportedOperationException.
%prep
%autosetup -c -T
mkdir actor-src slf4j-src stream-src pki-src remote-src
(cd actor-src && unzip -q %{SOURCE0})
(cd slf4j-src && unzip -q %{SOURCE1})
(cd stream-src && unzip -q %{SOURCE2})
(cd pki-src && unzip -q %{SOURCE3})
(cd remote-src && unzip -q %{SOURCE4})
cp -p actor-src/META-INF/LICENSE LICENSE
cp -p actor-src/META-INF/NOTICE NOTICE

# Flink disables Artery and uses the classic Netty transport. Omit the Aeron
# implementation and its large generated/native-adjacent dependency closure,
# while retaining the Artery TCP classes and shared remote serialization types.
rm -rf remote-src/org/apache/pekko/remote/artery/aeron
python3 - <<'PATCH'
assoc = 'remote-src/org/apache/pekko/remote/artery/Association.scala'
s = open(assoc).read()
s = s.replace('import pekko.remote.artery.aeron.AeronSink.GaveUpMessageException\n', '')
open(assoc, 'w').write(s)
provider = 'remote-src/org/apache/pekko/remote/RemoteActorRefProvider.scala'
s = open(provider).read()
s = s.replace('import pekko.remote.artery.aeron.ArteryAeronUdpTransport\n', '')
s = s.replace(
    'case ArterySettings.AeronUpd => new ArteryAeronUdpTransport(system, this)',
    'case ArterySettings.AeronUpd => throw new UnsupportedOperationException("The Aeron UDP transport is not included in this build")')
open(provider, 'w').write(s)
with open('remote-src/org/apache/pekko/remote/artery/GaveUpMessageException.scala', 'w') as stream:
    stream.write('''package org.apache.pekko.remote.artery\n\nimport scala.util.control.NoStackTrace\n\nprivate[remote] final class GaveUpMessageException(msg: String) extends RuntimeException(msg) with NoStackTrace\n''')
PATCH

python3 - <<'POMS'
poms = {
'pekko-actor.pom': ('pekko-actor_2.12', '''<dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>2.12.21</version></dependency><dependency><groupId>org.scala-lang.modules</groupId><artifactId>scala-java8-compat_2.12</artifactId><version>1.0.2</version></dependency><dependency><groupId>com.typesafe</groupId><artifactId>config</artifactId><version>1.4.5</version></dependency>'''),
'pekko-slf4j.pom': ('pekko-slf4j_2.12', '''<dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>2.12.21</version></dependency><dependency><groupId>org.apache.pekko</groupId><artifactId>pekko-actor_2.12</artifactId><version>%{version}</version></dependency><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency>'''),
'pekko-stream.pom': ('pekko-stream_2.12', '''<dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>2.12.21</version></dependency><dependency><groupId>org.apache.pekko</groupId><artifactId>pekko-actor_2.12</artifactId><version>%{version}</version></dependency><dependency><groupId>org.apache.pekko</groupId><artifactId>pekko-protobuf-v3_2.12</artifactId><version>%{version}</version></dependency><dependency><groupId>org.reactivestreams</groupId><artifactId>reactive-streams</artifactId><version>1.0.4</version></dependency><dependency><groupId>com.typesafe</groupId><artifactId>ssl-config-core_2.12</artifactId><version>0.7.1</version></dependency>'''),
'pekko-pki.pom': ('pekko-pki_2.12', '''<dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>2.12.21</version></dependency><dependency><groupId>org.apache.pekko</groupId><artifactId>pekko-actor_2.12</artifactId><version>%{version}</version></dependency><dependency><groupId>com.hierynomus</groupId><artifactId>asn-one</artifactId><version>0.6.0</version></dependency><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency>'''),
'pekko-remote.pom': ('pekko-remote_2.12', '''<dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>2.12.21</version></dependency><dependency><groupId>org.apache.pekko</groupId><artifactId>pekko-actor_2.12</artifactId><version>%{version}</version></dependency><dependency><groupId>org.apache.pekko</groupId><artifactId>pekko-stream_2.12</artifactId><version>%{version}</version></dependency><dependency><groupId>org.apache.pekko</groupId><artifactId>pekko-pki_2.12</artifactId><version>%{version}</version></dependency><dependency><groupId>org.agrona</groupId><artifactId>agrona</artifactId><version>1.22.0</version></dependency><dependency><groupId>io.netty</groupId><artifactId>netty-transport</artifactId><version>4.2.7.Final</version></dependency><dependency><groupId>io.netty</groupId><artifactId>netty-handler</artifactId><version>4.2.7.Final</version></dependency>'''),
}
for filename, (artifact, dependencies) in poms.items():
    with open(filename, 'w') as stream:
        stream.write('<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.pekko</groupId>')
        stream.write('<artifactId>' + artifact + '</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies>')
        stream.write(dependencies)
        stream.write('</dependencies></project>\n')
POMS

%build
scala_library=$(xmvn-resolve org.scala-lang:scala-library:2.12.21)
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:2.12.21)
scala_compiler=$(xmvn-resolve org.scala-lang:scala-compiler:2.12.21)
scala_xml=$(xmvn-resolve org.scala-lang.modules:scala-xml_2.12)
config_jar=$(xmvn-resolve com.typesafe:config:1.4.5)
compat_jar=$(xmvn-resolve org.scala-lang.modules:scala-java8-compat_2.12:1.0.2)
slf4j_jar=$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)
reactive_jar=$(xmvn-resolve org.reactivestreams:reactive-streams:1.0.4)
sslconfig_jar=$(xmvn-resolve com.typesafe:ssl-config-core_2.12:0.7.1)
protobuf_jar=$(xmvn-resolve org.apache.pekko:pekko-protobuf-v3_2.12:1.4.0)
asn_jar=$(xmvn-resolve com.hierynomus:asn-one:0.6.0)
agrona_jar=$(xmvn-resolve org.agrona:agrona:1.22.0)
netty_jar=$(xmvn-resolve io.netty:netty-all:4.2.7.Final)
compiler_cp="$scala_compiler:$scala_library:$scala_reflect:$scala_xml"

compile_module() {
    module="$1"
    cp="$2"
    src="$module-src"
    classes="target/$module-classes"
    install -d "$classes"
    find "$src" -type f \( -name '*.scala' -o -name '*.java' \) -print | LC_ALL=C sort > "target/$module-sources"
    java -Xmx4g -cp "$compiler_cp" scala.tools.nsc.Main -release:11 \
        -classpath "$scala_library:$cp" -d "$classes" @"target/$module-sources"
    find "$src" -type f -name '*.java' -print | LC_ALL=C sort > "target/$module-java-sources"
    if [ -s "target/$module-java-sources" ]; then
        javac --release 11 -encoding UTF-8 -cp "$classes:$scala_library:$cp" \
            -d "$classes" @"target/$module-java-sources"
    fi
    (cd "$src" && find . -type f ! -name '*.scala' ! -name '*.java' \
        ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -print0 | tar --null -cf - -T -) | \
        (cd "$classes" && tar xf -)
    jar --create --file "target/pekko-$module.jar" -C "$classes" .
}

actor_cp="$config_jar:$compat_jar"
compile_module actor "$actor_cp"
compile_module slf4j "target/pekko-actor.jar:$slf4j_jar"
compile_module stream "target/pekko-actor.jar:$reactive_jar:$sslconfig_jar:$protobuf_jar:$config_jar:$compat_jar"
compile_module pki "target/pekko-actor.jar:$asn_jar:$slf4j_jar"
compile_module remote "target/pekko-actor.jar:target/pekko-stream.jar:target/pekko-pki.jar:$netty_jar:$reactive_jar:$sslconfig_jar:$protobuf_jar:$config_jar:$compat_jar:$asn_jar:$slf4j_jar:$agrona_jar"

%mvn_artifact pekko-actor.pom target/pekko-actor.jar
%mvn_artifact pekko-slf4j.pom target/pekko-slf4j.jar
%mvn_artifact pekko-stream.pom target/pekko-stream.jar
%mvn_artifact pekko-pki.pom target/pekko-pki.jar
%mvn_artifact pekko-remote.pom target/pekko-remote.jar

%install
%mvn_install

%check
jar tf target/pekko-actor.jar | grep -Fx 'org/apache/pekko/actor/ActorSystem.class'
jar tf target/pekko-actor.jar | grep -Fx 'reference.conf'
jar tf target/pekko-slf4j.jar | grep -F 'org/apache/pekko/event/slf4j/Slf4jLogger.class'
jar tf target/pekko-stream.jar | grep -Fx 'org/apache/pekko/stream/StreamRefMessages.class'
jar tf target/pekko-stream.jar | grep -Fx 'reference.conf'
jar tf target/pekko-pki.jar | grep -Fx 'org/apache/pekko/pki/pem/DERPrivateKeyLoader.class'
jar tf target/pekko-remote.jar | grep -Fx 'org/apache/pekko/remote/WireFormats.class'
jar tf target/pekko-remote.jar | grep -Fx 'org/apache/pekko/remote/transport/netty/NettyTransport.class'
jar tf target/pekko-remote.jar | grep -Fx 'reference.conf'
! jar tf target/pekko-remote.jar | grep -q 'org/apache/pekko/remote/artery/aeron/'

%files -f .mfiles
%doc NOTICE
%license LICENSE

%changelog
%autochangelog
