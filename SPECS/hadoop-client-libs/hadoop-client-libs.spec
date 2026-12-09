# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hadoop-client-libs
Version:        3.5.0
Release:        %autorelease
Summary:        Java client libraries for Apache Hadoop
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND MIT
URL:            https://hadoop.apache.org/
VCS:            git:https://github.com/apache/hadoop.git
#!RemoteAsset:  sha256:45328a7e5a8fb29ca8503f33e5f0269f8fbbce8824ec9127426aad6d1d9af023
Source0:        https://downloads.apache.org/hadoop/common/hadoop-%{version}/hadoop-%{version}-src.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  protobuf25-compiler
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(org.apache.avro:avro-maven-plugin:1.11.4)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-guava)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-protobuf_3_25)
BuildRequires:  mvn(org.apache.kerby:kerb-core)
BuildRequires:  mvn(org.apache.kerby:kerb-util)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-war-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)

Requires:       mvn(org.slf4j:slf4j-api)

%description
The Apache Hadoop Java client API and runtime and their supporting modules.
The selected reactor builds the client libraries independently of the HBase
backed YARN Timeline Service.

%prep
%autosetup -n hadoop-%{version}-src
%pom_remove_plugin -r :maven-bundle-plugin
%pom_remove_plugin -r :maven-site-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_dep -r io.github.zhtttylz:jdiff
rm -rf hadoop-common-project/hadoop-annotations/src/main/java/org/apache/hadoop/classification/tools
%pom_remove_dep -r ch.qos.reload4j:reload4j
%pom_remove_dep -r org.slf4j:slf4j-reload4j
%pom_remove_dep -r io.dropwizard.metrics:metrics-core
%pom_remove_dep -r org.xerial.snappy:snappy-java
%pom_remove_dep -r com.nimbusds:nimbus-jose-jwt
%pom_remove_dep -r org.apache.zookeeper:zookeeper
%pom_remove_dep -r org.apache.curator:curator-framework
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
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:compilerArgs" hadoop-common-project/hadoop-annotations/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-jar-plugin']" hadoop-common-project/hadoop-auth/pom.xml
%pom_remove_plugin -r :directory-maven-plugin
%pom_remove_plugin -r :build-helper-maven-plugin
cp -a hadoop-common-project/hadoop-common/src/main/proto2-generated/. hadoop-common-project/hadoop-common/src/main/java/
%pom_xpath_set pom:properties/pom:maven-remote-resources-plugin.version 3.1.0
%pom_xpath_set pom:properties/pom:avro.version 1.11.4 hadoop-project/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:extensions/pom:extension[pom:artifactId='os-maven-plugin']" hadoop-project/pom.xml
# Keep the reduced client reactor offline-resolvable. Distribution, cloud,
# tool, and minicluster modules are not dependencies of the Hadoop client
# artifacts, but Maven still reads their POMs when they remain in the root
# aggregator.
%pom_disable_module hadoop-tools
%pom_disable_module hadoop-minicluster
%pom_disable_module hadoop-cloud-storage-project
%pom_disable_module hadoop-dist

%build
export HADOOP_PROTOC_PATH=%{_libexecdir}/protobuf25/protoc
# Use the release's generated legacy Protobuf sources on both architectures.
%mvn_build -j -f -- -P'non-x86_64,!x86_64' \
    -pl :hadoop-assemblies,:hadoop-client-api,:hadoop-client-runtime -am \
    -Dmaven.compiler.release=17 -DprotocExecutable="$HADOOP_PROTOC_PATH"

%install
%mvn_install

%check
client_api=hadoop-client-modules/hadoop-client-api/target/hadoop-client-api-%{version}.jar
client_runtime=hadoop-client-modules/hadoop-client-runtime/target/hadoop-client-runtime-%{version}.jar
jar tf "$client_api" > client-api-contents
grep -Fx 'org/apache/hadoop/fs/FileSystem.class' client-api-contents
java -cp "$client_api:$client_runtime:$(xmvn-resolve org.slf4j:slf4j-api)" org.apache.hadoop.util.VersionInfo > hadoop-version.txt
grep -Fx 'Hadoop %{version}' hadoop-version.txt

%files -f .mfiles
%doc README.txt
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/

%changelog
%autochangelog
