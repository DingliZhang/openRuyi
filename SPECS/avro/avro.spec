# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global __requires_exclude ^mvn\\(org\\.eclipse\\.jetty:jetty-.*\\)$

Name:           avro
Version:        1.11.4
Release:        %autorelease
Summary:        Apache Avro Java serialization library and Maven plugin
License:        Apache-2.0
URL:            https://avro.apache.org/
VCS:            git:https://github.com/apache/avro.git
#!RemoteAsset:  sha256:b9ccb61994b7827f84cbbcf66f3a15b536d08aee079e43d26226650382164d8c
Source0:        https://archive.apache.org/dist/avro/avro-%{version}/avro-src-%{version}.tar.gz
# Downstream-only: omit codecs requiring unavailable native JNI packages.
Patch0:         avro-no-snappy-zstd.patch
BuildArch:      noarch

BuildRequires:  javacc
BuildRequires:  javapackages-bootstrap
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:file-management)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.tukaani:xz)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  jetty9
Requires:       jetty9

%description
Apache Avro is a data serialization system. This package builds the core Java
library, compiler, and Maven plugin needed by the Hadoop ecosystem. The Snappy
and Zstandard codecs are omitted because their JNI dependencies are not yet
available in openRuyi.

%prep
%autosetup -n avro-src-%{version} -p1
rm -f .mvn/extensions.xml
rm lang/java/avro/src/main/java/org/apache/avro/file/{SnappyCodec,ZstandardCodec,ZstandardLoader}.java
rm lang/java/avro/src/main/java/org/apache/avro/reflect/FieldAccessUnsafe.java
for module in android ipc-netty trevni tools protobuf thrift archetypes grpc integration-test perf; do
    %pom_disable_module "$module" lang/java
done
%pom_remove_dep com.fasterxml.jackson:jackson-bom lang/java || true
%pom_change_dep :jackson-core com.fasterxml.jackson.core:jackson-core:2.14.3 lang/java/avro
%pom_change_dep :jackson-databind com.fasterxml.jackson.core:jackson-databind:2.14.3 lang/java/avro
%pom_change_dep :jackson-databind com.fasterxml.jackson.core:jackson-databind:2.14.3 lang/java/compiler
sed -i 's|<packaging>bundle</packaging>|<packaging>jar</packaging>|' \
    lang/java/avro/pom.xml lang/java/compiler/pom.xml lang/java/ipc/pom.xml lang/java/ipc-jetty/pom.xml lang/java/mapred/pom.xml
%pom_xpath_set pom:properties/pom:maven-plugin-plugin.version 3.9.0
%pom_xpath_set pom:properties/pom:maven-surefire-plugin.version 3.2.2
for prop in velocity.version=2.4.1 commons-text.version=1.14.0 commons-compress.version=1.28.0 tukaani.version=1.12 maven-core.version=3.9.11 ant.version=1.10.15 javacc-plugin.version=3.0.1; do
    name=${prop%%=*}
    value=${prop#*=}
    %pom_xpath_set "pom:properties/pom:${name}" "$value" lang/java
done
%pom_remove_plugin org.apache.rat:apache-rat-plugin || true
%pom_remove_plugin org.apache.maven.plugins:maven-enforcer-plugin || true
%pom_remove_plugin org.apache.maven.plugins:maven-enforcer-plugin lang/java/mapred || true
%pom_remove_plugin org.apache.maven.plugins:maven-gpg-plugin || true
%pom_remove_plugin org.apache.maven.plugins:maven-checkstyle-plugin lang/java || true
%pom_remove_plugin com.diffplug.spotless:spotless-maven-plugin lang/java || true
%pom_remove_plugin org.cyclonedx:cyclonedx-maven-plugin lang/java || true
%pom_remove_plugin org.apache.felix:maven-bundle-plugin lang/java || true
%pom_remove_plugin org.codehaus.mojo:exec-maven-plugin lang/java/compiler || true
%pom_remove_plugin org.javacc.plugin:javacc-maven-plugin lang/java/compiler || true
%pom_remove_plugin org.codehaus.mojo:build-helper-maven-plugin lang/java/compiler || true
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-plugin-plugin']/pom:executions/pom:execution[pom:id='generated-helpmojo']" lang/java/maven-plugin || true
%pom_remove_dep org.xerial.snappy:snappy-java lang/java/avro || true
%pom_remove_dep com.github.luben:zstd-jni lang/java/avro || true
%pom_remove_dep org.xerial.snappy:snappy-java lang/java/ipc || true
%pom_remove_dep com.github.luben:zstd-jni lang/java/ipc || true
%pom_change_dep org.eclipse.jetty:jetty-server org.eclipse.jetty:jetty-server:9.4.58.v20250814 lang/java/ipc-jetty
%pom_change_dep org.eclipse.jetty:jetty-servlet org.eclipse.jetty:jetty-servlet:9.4.58.v20250814 lang/java/ipc-jetty
%pom_change_dep org.eclipse.jetty:jetty-util org.eclipse.jetty:jetty-util:9.4.58.v20250814 lang/java/ipc-jetty
%pom_remove_dep org.apache.hadoop:hadoop-client lang/java/mapred || true
%pom_add_dep org.apache.hadoop:hadoop-common:3.5.0:provided lang/java/mapred
%pom_add_dep org.apache.hadoop:hadoop-mapreduce-client-core:3.5.0:provided lang/java/mapred
python3 - <<'PYAVROMAPRED'
from pathlib import Path
p = Path('lang/java/mapred/src/main/java/org/apache/avro/mapred/AvroOutputFormat.java')
s = p.read_text()
for line in [
    'import static org.apache.avro.file.DataFileConstants.ZSTANDARD_CODEC;\n',
    'import static org.apache.avro.file.CodecFactory.DEFAULT_ZSTANDARD_LEVEL;\n',
    'import static org.apache.avro.file.CodecFactory.DEFAULT_ZSTANDARD_BUFFERPOOL;\n',
    '      int zstdLevel = job.getInt(ZSTD_LEVEL_KEY, DEFAULT_ZSTANDARD_LEVEL);\n',
    '      boolean zstdBufferPool = job.getBoolean(ZSTD_BUFFERPOOL_KEY, DEFAULT_ZSTANDARD_BUFFERPOOL);\n',
]:
    assert line in s, line
    s = s.replace(line, '')
old = '        } else if (codecName.equals(ZSTANDARD_CODEC)) {\n          factory = CodecFactory.zstandardCodec(zstdLevel, false, zstdBufferPool);\n'
assert old in s
s = s.replace(old, '', 1)
p.write_text(s)
p = Path('lang/java/mapred/src/main/java/org/apache/avro/mapreduce/AvroOutputFormatBase.java')
s = p.read_text()
for line in [
    'import static org.apache.avro.file.CodecFactory.DEFAULT_ZSTANDARD_BUFFERPOOL;\n',
    'import static org.apache.avro.file.CodecFactory.DEFAULT_ZSTANDARD_LEVEL;\n',
]:
    assert line in s, line
    s = s.replace(line, '')
old = '      int zstdLevel = context.getConfiguration().getInt(org.apache.avro.mapred.AvroOutputFormat.ZSTD_LEVEL_KEY,\n          DEFAULT_ZSTANDARD_LEVEL);\n      boolean zstdBufferPool = context.getConfiguration()\n          .getBoolean(org.apache.avro.mapred.AvroOutputFormat.ZSTD_BUFFERPOOL_KEY, DEFAULT_ZSTANDARD_BUFFERPOOL);\n'
assert old in s
s = s.replace(old, '', 1)
old = '      } else if (DataFileConstants.ZSTANDARD_CODEC.equals(outputCodec)) {\n        return CodecFactory.zstandardCodec(zstdLevel, false, zstdBufferPool);\n'
assert old in s
s = s.replace(old, '', 1)
p.write_text(s)
PYAVROMAPRED
%pom_remove_dep org.hamcrest:hamcrest-library lang/java/avro || true
%pom_remove_dep org.mockito:mockito-core lang/java/avro || true
%pom_remove_dep org.apache.maven:maven-compat lang/java/maven-plugin || true
%pom_remove_dep org.apache.maven.plugin-testing:maven-plugin-testing-tools lang/java/maven-plugin || true
%pom_remove_dep org.apache.maven.plugin-testing:maven-plugin-testing-harness lang/java/maven-plugin || true

%build
%mvn_compat_version org.apache.avro:avro %{version}
%mvn_compat_version org.apache.avro:avro-compiler %{version}
%mvn_compat_version org.apache.avro:avro-maven-plugin %{version}
%mvn_compat_version org.apache.avro:avro-ipc %{version}
%mvn_compat_version org.apache.avro:avro-ipc-jetty %{version}
%mvn_compat_version org.apache.avro:avro-mapred %{version}
javacc_jar=$(xmvn-resolve net.java.dev.javacc:javacc)
install -d target/javacc
java -cp "$javacc_jar" javacc \
    -OUTPUT_DIRECTORY="$PWD/target/javacc" \
    lang/java/compiler/src/main/javacc/org/apache/avro/compiler/idl/idl.jj
install -pm 0644 target/javacc/*.java \
    lang/java/compiler/src/main/java/org/apache/avro/compiler/idl/
%mvn_build -j -f -- -pl :avro,:avro-compiler,:avro-maven-plugin,:avro-ipc,:avro-ipc-jetty,:avro-mapred -am \
    -Dmaven.compiler.source=8 -Dmaven.compiler.target=8

%install
# XMvn records a transient generated consumer POM that is deleted before installation.
python3 - <<'PYEOF'
import os, re, shutil
plan = open('.xmvn-reactor').read()
for path in sorted(set(re.findall(r'[^"<>]*target/consumer-[0-9]+\.pom', plan))):
    if not os.path.exists(path):
        shutil.copyfile('pom.xml', path)
PYEOF
%mvn_install

%check
jar tf lang/java/avro/target/avro-%{version}.jar | grep -Fx 'org/apache/avro/Schema.class'
jar tf lang/java/compiler/target/avro-compiler-%{version}.jar | grep -Fx 'org/apache/avro/compiler/specific/SpecificCompiler.class'
jar tf lang/java/maven-plugin/target/avro-maven-plugin-%{version}.jar | grep -Fx 'org/apache/avro/mojo/SchemaMojo.class'
jar tf lang/java/mapred/target/avro-mapred-%{version}.jar | grep -Fx 'org/apache/avro/mapred/AvroJob.class'

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
