# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hadoop_home   %{_libexecdir}/hadoop
%global java_home     %{_libdir}/jvm/java-25-openjdk
%global protobuf_home %{_libdir}/protobuf25

%global __provides_exclude_from ^%{hadoop_home}/lib/native/
%global __requires_exclude ^lib(hadoop|hdfs|hdfspp|nativetask)\\.so.*$

Name:           hadoop
Version:        3.5.0
Release:        %autorelease
Summary:        Distributed storage and data processing framework
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND MIT
URL:            https://hadoop.apache.org/
VCS:            git:https://github.com/apache/hadoop.git
#!RemoteAsset:  sha256:45328a7e5a8fb29ca8503f33e5f0269f8fbbce8824ec9127426aad6d1d9af023
Source0:        https://downloads.apache.org/hadoop/common/hadoop-%{version}/hadoop-%{version}-src.tar.gz

# Downstream: use the packaged GoogleTest for the offline libhdfspp build.
Patch2000:      2000-use-system-googletest.patch
# Downstream: exclude test fixtures from the distribution assemblies.
Patch2001:      2001-skip-test-fixtures-in-assemblies.patch

BuildRequires:  boost-devel
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  grpc-java-protoc-plugin
BuildRequires:  gtest-devel
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  protobuf25-devel
BuildRequires:  python3
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(snappy)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  cyrus-sasl-devel
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.avro:avro-maven-plugin:1.11.4)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-guava)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-protobuf_3_25)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-war-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)

BuildRequires:  mvn(org.apache.commons:commons-configuration2)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-jaxb-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider)
BuildRequires:  mvn(com.google.inject.extensions:guice-servlet)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(net.jodah:failsafe)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.kerby:kerb-core)
BuildRequires:  mvn(org.apache.kerby:kerb-util)
BuildRequires:  mvn(at.yawk.lz4:lz4-java)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(com.jcraft:jsch)
BuildRequires:  mvn(commons-net:commons-net)
BuildRequires:  mvn(jakarta.servlet.jsp:jakarta.servlet.jsp-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
Requires:       java-25-openjdk-headless

%description
Apache Hadoop provides the Hadoop Distributed File System (HDFS), the YARN
resource manager, and the MapReduce processing framework. It includes command
line clients and the native compression and filesystem libraries.

%prep
%autosetup -n hadoop-%{version}-src -p1
%pom_remove_plugin -r :maven-bundle-plugin
%pom_remove_plugin -r :maven-site-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :license-maven-plugin
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_xpath_set pom:properties/pom:maven-remote-resources-plugin.version 3.1.0
%pom_xpath_set pom:properties/pom:avro.version 1.11.4 hadoop-project/pom.xml
sed -i -e 's|<reload4j.version>1.2.22</reload4j.version>|<reload4j.version>1.2.25</reload4j.version>|' hadoop-project/pom.xml
%pom_remove_plugin -r :directory-maven-plugin
%pom_remove_plugin -r :build-helper-maven-plugin
%pom_remove_dep -r io.github.zhtttylz:jdiff
%pom_remove_dep -r org.xerial.snappy:snappy-java
%pom_remove_dep -r com.nimbusds:nimbus-jose-jwt
%pom_remove_dep -r org.apache.zookeeper:zookeeper
%pom_remove_dep -r org.apache.curator:curator-client
%pom_remove_dep -r org.apache.curator:curator-framework
%pom_remove_dep -r org.apache.curator:curator-recipes
%pom_remove_dep -r io.dropwizard.metrics:metrics-core
%pom_remove_dep -r jakarta.activation:jakarta.activation-api
%pom_remove_dep -r org.glassfish.jaxb:jaxb-runtime
%pom_remove_dep -r org.eclipse.jetty:jetty-server
%pom_remove_dep -r org.eclipse.jetty:jetty-util
%pom_remove_dep -r org.eclipse.jetty:jetty-servlet
%pom_remove_dep -r org.eclipse.jetty:jetty-webapp
%pom_remove_dep -r org.eclipse.jetty.websocket:websocket-client
%pom_remove_dep -r org.glassfish.jersey.core:jersey-server
%pom_remove_dep -r org.glassfish.jersey.containers:jersey-container-servlet
%pom_remove_dep -r org.glassfish.jersey.inject:jersey-hk2
%pom_remove_dep -r io.netty:netty-handler
%pom_remove_dep -r io.netty:netty-transport-native-epoll
%pom_remove_dep -r dnsjava:dnsjava
%pom_remove_dep -r org.wildfly.openssl:wildfly-openssl
%pom_remove_dep -r org.wildfly.openssl:wildfly-openssl-java
%pom_remove_dep -r org.slf4j:slf4j-reload4j
rm -f hadoop-common-project/hadoop-auth/src/main/java/org/apache/hadoop/security/authentication/server/JWTRedirectAuthenticationHandler.java
rm -f hadoop-common-project/hadoop-auth/src/main/java/org/apache/hadoop/security/authentication/util/ZKSignerSecretProvider.java
rm -f hadoop-common-project/hadoop-auth/src/main/java/org/apache/hadoop/security/authentication/util/ZookeeperClient.java
python3 - <<'PATCH'
p = 'hadoop-common-project/hadoop-auth/src/main/java/org/apache/hadoop/security/authentication/server/AuthenticationFilter.java'
s = open(p).read()
s = s.replace("""    } else if (\"zookeeper\".equals(name)) {
      provider = new ZKSignerSecretProvider();
      provider.init(config, ctx, validity);
""", """    } else if (\"zookeeper\".equals(name)) {
      throw new UnsupportedOperationException(
          \"The ZooKeeper signer secret provider is not available\");
""")
s = s.replace("""    return clazz != FileSignerSecretProvider.class && clazz !=
        RandomSignerSecretProvider.class && clazz != ZKSignerSecretProvider
        .class;
""", """    return clazz != FileSignerSecretProvider.class &&
        clazz != RandomSignerSecretProvider.class;
""")
open(p, 'w').write(s)
PATCH
rm -rf hadoop-common-project/hadoop-annotations/src/main/java/org/apache/hadoop/classification/tools
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:compilerArgs" hadoop-common-project/hadoop-annotations/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-jar-plugin']" hadoop-common-project/hadoop-auth/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-jar-plugin']" hadoop-project-dist/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:extensions/pom:extension[pom:artifactId='os-maven-plugin']" hadoop-project/pom.xml

# The container-storage-interface plugin and the HBase-backed timeline service
# are optional integrations.  Omitting them also avoids the Hadoop/HBase build
# dependency cycle in the initial offline package closure.
python3 - <<'PYEOF'
import os, re
for pom, modules in {
    'pom.xml': ['hadoop-cloud-storage-project'],
    'hadoop-yarn-project/hadoop-yarn/pom.xml': ['hadoop-yarn-csi'],
    'hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server/pom.xml': [
        'hadoop-yarn-server-timelineservice-hbase',
        'hadoop-yarn-server-timelineservice-hbase-tests',
    ],
}.items():
    text = open(pom).read()
    for module in modules:
        text = re.sub(r'\s*<module>' + re.escape(module) + r'</module>', '', text)
    open(pom, 'w').write(text)
for root, dirs, files in os.walk('.'):
    if 'pom.xml' not in files:
        continue
    path = os.path.join(root, 'pom.xml')
    text = open(path).read()
    updated = re.sub(
        r'(?ms)^\s*<dependency>\s*<groupId>org\.apache\.hbase</groupId>\s*'
        r'<artifactId>hbase-client</artifactId>.*?</dependency>\s*',
        '', text)
    if updated != text:
        open(path, 'w').write(updated)
PYEOF

# Use the system Protobuf 25 compiler for generated Java sources.
%pom_xpath_replace "pom:plugin[pom:groupId='org.xolstice.maven.plugins']/pom:configuration/pom:protocArtifact" \
    '<protocExecutable>${protoc.path}</protocExecutable>' hadoop-project

%build
%set_build_flags
export JAVA_HOME=%{java_home}
export PROTOBUF_HOME=%{protobuf_home}
export HADOOP_PROTOC_PATH=%{_libexecdir}/protobuf25/protoc
export PATH=%{protobuf_home}/bin:$PATH
export CMAKE_POLICY_VERSION_MINIMUM=3.5

# Use the legacy Protobuf sources shipped by upstream on both architectures.
%mvn_build -j -f -- -P'dist,native,non-x86_64,!x86_64' -Dtar \
    -Dprotobuf.compiler.version=PATH -Drequire.openssl -Drequire.snappy -Drequire.zstd -Dmaven.compiler.release=17

%install
%mvn_install

distribution=hadoop-dist/target/hadoop-%{version}
install -d %{buildroot}%{hadoop_home}/etc %{buildroot}%{_bindir} \
    %{buildroot}%{_sysconfdir}/hadoop
cp -a "$distribution"/{bin,include,lib,libexec,sbin,share} %{buildroot}%{hadoop_home}/
cp -a "$distribution/etc/hadoop/." %{buildroot}%{_sysconfdir}/hadoop/
ln -rs %{buildroot}%{_sysconfdir}/hadoop %{buildroot}%{hadoop_home}/etc/hadoop

find %{buildroot}%{hadoop_home} %{buildroot}%{_sysconfdir}/hadoop \
    -type f -name '*.cmd' -delete
%mvn_subst %{buildroot}%{hadoop_home}/share/hadoop

for command in hadoop hdfs mapred yarn; do
    cat > "%{buildroot}%{_bindir}/$command" <<SCRIPT
#!/bin/sh
export JAVA_HOME=\${JAVA_HOME:-%{java_home}}
exec %{hadoop_home}/bin/$command "\$@"
SCRIPT
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done

%check
export JAVA_HOME=%{java_home}
distribution="$PWD/hadoop-dist/target/hadoop-%{version}"
"$distribution/bin/hadoop" version > hadoop-version.txt
grep -Fx 'Hadoop %{version}' hadoop-version.txt
test -e "$distribution/lib/native/libhadoop.so"

%files -f .mfiles
%doc README.txt
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/
%config(noreplace) %{_sysconfdir}/hadoop/
%{_bindir}/hadoop
%{_bindir}/hdfs
%{_bindir}/mapred
%{_bindir}/yarn
%{hadoop_home}/

%changelog
%autochangelog
