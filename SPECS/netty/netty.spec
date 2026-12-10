# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
%global tcnative_version 2.0.74.Final

Name:           netty
Version:        4.2.7.Final
Release:        %autorelease
Summary:        Netty asynchronous event-driven network framework
License:        Apache-2.0
URL:            https://netty.io/
VCS:            git:https://github.com/netty/netty.git
#!RemoteAsset:  sha256:0b5d0b0498d009ddcfaf2b48a84f23f9380f82dafd8b0061406baf895349080c
Source0:        %{maven_central_mirror}/io/netty/netty-common/%{version}/netty-common-%{version}-sources.jar
#!RemoteAsset:  sha256:b2142cc082e763042e1a50649808da1a29601f0e471f0ca4f8082cacc69950fa
Source1:        %{maven_central_mirror}/io/netty/netty-buffer/%{version}/netty-buffer-%{version}-sources.jar
#!RemoteAsset:  sha256:9b12f5d5e1edae491f755e0088c4c88cbf1b73b8a813a92ca34f87c4d4dcd6fb
Source2:        %{maven_central_mirror}/io/netty/netty-transport/%{version}/netty-transport-%{version}-sources.jar
#!RemoteAsset:  sha256:df7daca72537921c8fd5c03ebb40bafe21493885adc5d08dc7fbae4da42b0dcb
Source3:        %{maven_central_mirror}/io/netty/netty-resolver/%{version}/netty-resolver-%{version}-sources.jar
#!RemoteAsset:  sha256:3104aa589a12bd40a2232d3c2d93582491acf3ea5a0ea40783c47fdf01939743
Source4:        %{maven_central_mirror}/io/netty/netty-codec-base/%{version}/netty-codec-base-%{version}-sources.jar
#!RemoteAsset:  sha256:b77a37dce702a99b2382350c46ec59bad6098465506cf1d4ce8078d1c2ba7268
Source5:        %{maven_central_mirror}/io/netty/netty-handler/%{version}/netty-handler-%{version}-sources.jar
#!RemoteAsset:  sha256:d970275a34fe1fc73d293e2badcdbb0083dec16113fef63362442ef793833586
Source6:        %{maven_central_mirror}/io/netty/netty-transport-native-unix-common/%{version}/netty-transport-native-unix-common-%{version}-sources.jar
#!RemoteAsset:  sha256:f1644c8c010f6b0fd2d5145807a9979cb7a63161c963423c80ab405a33b54824
Source7:        %{maven_central_mirror}/io/netty/netty-transport-classes-epoll/%{version}/netty-transport-classes-epoll-%{version}-sources.jar
#!RemoteAsset:  sha256:9f5fe089be87478af3430b8a2ea478eb23a22090a7ef5f3c3f4904d5893a7a2d
Source8:        %{maven_central_mirror}/io/netty/netty-transport-classes-kqueue/%{version}/netty-transport-classes-kqueue-%{version}-sources.jar
#!RemoteAsset:  sha256:49aa58ef460de5334b4a42a9dc471453eeabaa6aedab0a1b067f19ebb2cfca7f
Source9:        %{maven_central_mirror}/io/netty/netty-tcnative-classes/%{tcnative_version}/netty-tcnative-classes-%{tcnative_version}-sources.jar
#!RemoteAsset:  sha256:e715f4fed83a385912b87b1206ffe01ab693ef5cd5dcc7af30256797c2469a6b
Source10:       %{maven_central_mirror}/io/netty/netty-pkitesting/%{version}/netty-pkitesting-%{version}-sources.jar
#!RemoteAsset:  sha256:6cbd0b5dde73ef587366662ac4fde9446165d7d40b2074d8992d98c7296a7552
Source11:       %{maven_central_mirror}/io/netty/netty-codec-http/%{version}/netty-codec-http-%{version}-sources.jar
#!RemoteAsset:  sha256:de0a1cdcfc2d564e99589d53fe9888e1f2739803df597911618e859b3d03efcb
Source12:       %{maven_central_mirror}/io/netty/netty-codec-protobuf/%{version}/netty-codec-protobuf-%{version}-sources.jar
Source13:       LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.jetbrains:annotations) = 26.0.2
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api) = 2.24.3
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on) = 1.82
BuildRequires:  mvn(com.google.protobuf:protobuf-java) = 4.34.0

%description
Netty is an asynchronous event-driven network application framework. This
package builds the core Java artifacts needed by Hadoop, Spark, Flink, and
HBase. Native epoll, kqueue, and OpenSSL libraries are not included; the Java
classes retain the normal runtime fallback to NIO and JDK TLS.

%prep
%autosetup -c -T
install -d modules
for spec in \
    netty-common:%{SOURCE0} \
    netty-buffer:%{SOURCE1} \
    netty-transport:%{SOURCE2} \
    netty-resolver:%{SOURCE3} \
    netty-codec-base:%{SOURCE4} \
    netty-handler:%{SOURCE5} \
    netty-transport-native-unix-common:%{SOURCE6} \
    netty-transport-classes-epoll:%{SOURCE7} \
    netty-transport-classes-kqueue:%{SOURCE8} \
    netty-tcnative-classes:%{SOURCE9} \
    netty-pkitesting:%{SOURCE10} \
    netty-codec-http:%{SOURCE11} \
    netty-codec-protobuf:%{SOURCE12}; do
    module=${spec%%:*}
    source=${spec#*:}
    install -d "modules/$module"
    unzip -q "$source" -d "modules/$module"
done
cp -p %{SOURCE13} LICENSE
# HTTP content compression and websocket deflate support require optional
# compression backends outside this bootstrap.  Keep the core HTTP codec.
rm -rf modules/netty-codec-http/io/netty/handler/codec/http/websocketx
rm -f modules/netty-codec-protobuf/io/netty/handler/codec/protobuf/*Nano.java
sed -i '/com.google.protobuf.nano/d' modules/netty-codec-protobuf/io/netty/handler/codec/protobuf/ProtobufVarint32*.java # PROTOBUFNANOIMPORTS
for file in \
    modules/netty-codec-http/io/netty/handler/codec/spdy/SpdyHeaderBlockJZlibEncoder.java \
    modules/netty-codec-http/io/netty/handler/codec/http/HttpContentDecompressor.java \
    modules/netty-codec-http/io/netty/handler/codec/http/HttpContentCompressor.java; do
    rm -f "$file"
done
python3 - <<'PYEOF'
import os
import re

# Netty's source jars include optional GraalVM, BlockHound, Log4j 1.x,
# commons-logging, Conscrypt, and Bouncy Castle integration. Keep the core
# implementation and the SLF4J/Log4j2 integration while omitting integrations
# whose dependency closures are not part of this package.
common = 'modules/netty-common'
for path in (
    'io/netty/util/NetUtilSubstitutions.java',
    'io/netty/util/internal/Hidden.java',
):
    os.remove(os.path.join(common, path))
for root, dirs, files in os.walk(common):
    if root.endswith('io/netty/util/internal/svm'):
        for f in files:
            os.remove(os.path.join(root, f))
    for f in files:
        if f.startswith(('CommonsLogger', 'Log4JLogger')) or 'Substitution' in f:
            victim = os.path.join(root, f)
            if os.path.exists(victim):
                os.remove(victim)
p = common + '/io/netty/util/internal/logging/InternalLoggerFactory.java'
s = open(p).read()
s = re.sub(r'\n        f = useLog4JLoggerFactory\(name\);\n        if \(f != null\) \{\n            return f;\n        \}\n', '\n', s)
s = re.sub(r'\n    private static InternalLoggerFactory useLog4JLoggerFactory\(String name\) \{.*?\n    \}\n', '\n', s, flags=re.S)
open(p, 'w').write(s)

svm_dir = 'modules/netty-buffer/io/netty/buffer/svm'
if os.path.isdir(svm_dir):
    for f in os.listdir(svm_dir):
        os.remove(os.path.join(svm_dir, f))

handler = 'modules/netty-handler'
for root, dirs, files in os.walk(handler + '/io/netty/handler/ssl'):
    for f in list(files):
        if f.startswith(('Conscrypt', 'BouncyCastle')):
            os.remove(os.path.join(root, f))

p = handler + '/io/netty/handler/ssl/SslHandler.java'
s = open(p).read()
s = re.sub(r'        CONSCRYPT\(true, COMPOSITE_CUMULATOR\) \{.*?\n        \},\n        JDK', '        JDK', s, flags=re.S)
s = s.replace('engine instanceof ConscryptAlpnSslEngine ? CONSCRYPT : JDK', 'JDK')
open(p, 'w').write(s)

p = handler + '/io/netty/handler/ssl/JdkAlpnApplicationProtocolNegotiator.java'
s = open(p).read()
s = s.replace('import io.netty.handler.ssl.util.BouncyCastleUtil;\n', '')
s = re.sub(r'private static final boolean AVAILABLE = .*?;\n',
           'private static final boolean AVAILABLE = JdkAlpnSslUtils.supportsAlpn();\n', s, count=1, flags=re.S)
s = re.sub(r'            if \(Conscrypt\.isEngineSupported\(engine\)\) \{.*?\n            \}\n', '', s, flags=re.S)
s = re.sub(r'            if \(BouncyCastleUtil\.isBcJsseInUse\(engine\).*?\n            \}\n', '', s, flags=re.S)
open(p, 'w').write(s)

p = handler + '/io/netty/handler/ssl/SslContext.java'
s = open(p).read()
s = s.replace('import io.netty.handler.ssl.util.BouncyCastleUtil;\n', '')
s = re.sub(r'\n        // try BC first, if this fail fallback to original key extraction process\n        if \(tryBouncyCastle && BouncyCastleUtil\.isBcPkixAvailable\(\)\) \{.*?\n        \}\n', '\n', s, flags=re.S)
s = re.sub(r'\n        // try BC first, if this fail fallback to original key extraction process\n        if \(BouncyCastleUtil\.isBcPkixAvailable\(\)\) \{.*?\n        \}\n', '\n', s, flags=re.S)
open(p, 'w').write(s)

p = handler + '/io/netty/handler/ssl/util/SelfSignedCertificate.java'
s = open(p).read()
s = re.sub(r'        boolean generateBc\(\) \{.*?\n        \}\n',
           '        boolean generateBc() {\n            return false;\n        }\n', s, count=1, flags=re.S)
open(p, 'w').write(s)

# Write compact Maven descriptors. Versions are exact because Spark's Netty
# revision is part of its public dependency closure.
def pom(artifact, version, deps=()):
    dep_xml = ''.join(
        '<dependency><groupId>{}</groupId><artifactId>{}</artifactId><version>{}</version></dependency>'.format(*d)
        for d in deps)
    return ('<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion>'
            '<groupId>io.netty</groupId><artifactId>{}</artifactId><version>{}</version><packaging>jar</packaging>'
            '<dependencies>{}</dependencies></project>').format(artifact, version, dep_xml)

def dep(artifact, version='%{version}'):
    return ('io.netty', artifact, version)

v = '%{version}'
tv = '%{tcnative_version}'
poms = {
    'netty-common': pom('netty-common', v),
    'netty-resolver': pom('netty-resolver', v, [dep('netty-common')]),
    'netty-buffer': pom('netty-buffer', v, [dep('netty-common')]),
    'netty-transport': pom('netty-transport', v, [dep('netty-common'), dep('netty-buffer'), dep('netty-resolver')]),
    'netty-codec-base': pom('netty-codec-base', v, [dep('netty-common'), dep('netty-buffer'), dep('netty-transport')]),
    'netty-codec': pom('netty-codec', v, [dep('netty-codec-base')]),
    'netty-codec-http': pom('netty-codec-http', v, [dep('netty-common'), dep('netty-buffer'), dep('netty-transport'), dep('netty-codec-base'), dep('netty-handler')]),
    'netty-codec-protobuf': pom('netty-codec-protobuf', v, [dep('netty-common'), dep('netty-buffer'), dep('netty-transport'), dep('netty-codec-base'), ('com.google.protobuf', 'protobuf-java', '4.34.0')]),
    'netty-tcnative-classes': pom('netty-tcnative-classes', tv),
    'netty-pkitesting': pom('netty-pkitesting', v, [dep('netty-common'), ('org.bouncycastle', 'bcprov-jdk18on', '1.82')]),
    'netty-transport-native-unix-common': pom('netty-transport-native-unix-common', v, [dep('netty-common'), dep('netty-buffer'), dep('netty-transport')]),
    'netty-transport-classes-epoll': pom('netty-transport-classes-epoll', v, [dep('netty-common'), dep('netty-buffer'), dep('netty-transport'), dep('netty-transport-native-unix-common')]),
    'netty-transport-classes-kqueue': pom('netty-transport-classes-kqueue', v, [dep('netty-common'), dep('netty-buffer'), dep('netty-transport'), dep('netty-transport-native-unix-common')]),
    'netty-handler': pom('netty-handler', v, [dep('netty-common'), dep('netty-buffer'), dep('netty-transport'), dep('netty-resolver'), dep('netty-codec-base'), dep('netty-tcnative-classes', tv), dep('netty-pkitesting')]),
}
poms['netty-all'] = pom('netty-all', v, [dep(x) for x in (
    'netty-common', 'netty-buffer', 'netty-transport', 'netty-resolver', 'netty-codec-base', 'netty-codec',
    'netty-handler', 'netty-codec-http', 'netty-codec-protobuf', 'netty-transport-native-unix-common', 'netty-transport-classes-epoll',
    'netty-transport-classes-kqueue')])
for artifact, xml in poms.items():
    open(artifact + '.pom', 'w').write(xml)
PYEOF

%build
annotations=$(xmvn-resolve org.jetbrains:annotations:26.0.2)
slf4j=$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)
log4j=$(xmvn-resolve org.apache.logging.log4j:log4j-api:2.24.3)
bcprov=$(xmvn-resolve org.bouncycastle:bcprov-jdk18on:1.82)
protobuf=$(xmvn-resolve com.google.protobuf:protobuf-java:4.34.0)
basecp="$annotations:$slf4j:$log4j"

compile_module() {
    module=$1
    shift
    cp=$1
    shift
    install -d "modules/$module/classes"
    find "modules/$module/io" -type f -name '*.java' -print | LC_ALL=C sort > "modules/$module/sources"
    javac --release 17 -encoding UTF-8 -cp "$cp" -d "modules/$module/classes" @"modules/$module/sources"
    jar --create --file "target/$module.jar" -C "modules/$module/classes" .
}

install -d target
compile_module netty-tcnative-classes "$basecp"
compile_module netty-common "$basecp"
compile_module netty-resolver "modules/netty-common/classes:$basecp"
compile_module netty-buffer "modules/netty-common/classes:$basecp"
compile_module netty-transport "modules/netty-common/classes:modules/netty-resolver/classes:modules/netty-buffer/classes:$basecp"
compile_module netty-transport-native-unix-common "modules/netty-common/classes:modules/netty-resolver/classes:modules/netty-buffer/classes:modules/netty-transport/classes:$basecp"
compile_module netty-transport-classes-epoll "modules/netty-common/classes:modules/netty-resolver/classes:modules/netty-buffer/classes:modules/netty-transport/classes:modules/netty-transport-native-unix-common/classes:$basecp"
compile_module netty-transport-classes-kqueue "modules/netty-common/classes:modules/netty-resolver/classes:modules/netty-buffer/classes:modules/netty-transport/classes:modules/netty-transport-native-unix-common/classes:$basecp"
compile_module netty-codec-base "modules/netty-common/classes:modules/netty-resolver/classes:modules/netty-buffer/classes:modules/netty-transport/classes:$basecp"
compile_module netty-pkitesting "modules/netty-common/classes:$bcprov:$basecp"
compile_module netty-handler "modules/netty-common/classes:modules/netty-resolver/classes:modules/netty-buffer/classes:modules/netty-transport/classes:modules/netty-codec-base/classes:modules/netty-transport-native-unix-common/classes:modules/netty-tcnative-classes/classes:modules/netty-pkitesting/classes:$bcprov:$basecp"
compile_module netty-codec-http "modules/netty-common/classes:modules/netty-resolver/classes:modules/netty-buffer/classes:modules/netty-transport/classes:modules/netty-codec-base/classes:modules/netty-handler/classes:$basecp"
compile_module netty-codec-protobuf "modules/netty-common/classes:modules/netty-resolver/classes:modules/netty-buffer/classes:modules/netty-transport/classes:modules/netty-codec-base/classes:$protobuf:$basecp"

jar --create --file target/netty-codec.jar -C modules/netty-codec-base/classes .
install -d target/netty-all-classes
for module in     netty-common netty-resolver netty-buffer netty-transport netty-codec-base     netty-tcnative-classes netty-pkitesting netty-transport-native-unix-common     netty-transport-classes-epoll netty-transport-classes-kqueue netty-handler netty-codec-http netty-codec-protobuf; do
    (cd "modules/$module/classes" && tar -cf - .) | (cd target/netty-all-classes && tar -xf -)
done
jar --create --file target/netty-all.jar -C target/netty-all-classes .

for artifact in \
    netty-common netty-resolver netty-buffer netty-transport netty-codec-base netty-codec \
    netty-tcnative-classes netty-pkitesting netty-transport-native-unix-common \
    netty-transport-classes-epoll netty-transport-classes-kqueue netty-handler netty-codec-http netty-codec-protobuf netty-all; do
    %mvn_artifact "$artifact.pom" "target/$artifact.jar"
done

%install
%mvn_install

%check
jar tf target/netty-common.jar | grep -Fx 'io/netty/util/concurrent/EventExecutor.class'
jar tf target/netty-transport.jar | grep -Fx 'io/netty/channel/nio/NioEventLoopGroup.class'
jar tf target/netty-all.jar | grep -Fx 'io/netty/handler/codec/http/HttpRequest.class'
jar tf target/netty-all.jar | grep -Fx 'io/netty/handler/codec/protobuf/ProtobufVarint32FrameDecoder.class'
jar tf target/netty-all.jar | grep -Fx 'io/netty/channel/Channel.class'
jar tf target/netty-handler.jar | grep -Fx 'io/netty/handler/ssl/SslContext.class'
jar tf target/netty-transport-classes-epoll.jar | grep -Fx 'io/netty/channel/epoll/EpollEventLoopGroup.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
