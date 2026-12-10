# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global __provides_exclude ^mvn\\(org\\.apache\\.avro:.*$

Name:           avro-bootstrap
Version:        1.11.4
Release:        %autorelease
Summary:        Bootstrap subset of Apache Avro Java artifacts
License:        Apache-2.0
URL:            https://avro.apache.org/
VCS:            git:https://github.com/apache/avro.git
#!RemoteAsset:  sha256:740116a9bb87a60489629b647553169fc39fb268b7a38bda77d7fd50c627ef25
Source0:        https://github.com/apache/avro/archive/refs/tags/release-%{version}.tar.gz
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

%description
Bootstrap subset of Apache Avro containing only the core library, compiler,
and Maven plugin.  Hadoop requires these artifacts while the complete Avro
package itself requires Hadoop for its mapred module.  This package exists to
break that bootstrap cycle; it does not replace the complete avro package.

%prep
%autosetup -n avro-release-%{version} -p1
rm -f .mvn/extensions.xml
rm lang/java/avro/src/main/java/org/apache/avro/file/{SnappyCodec,ZstandardCodec,ZstandardLoader}.java
rm lang/java/avro/src/main/java/org/apache/avro/reflect/FieldAccessUnsafe.java
for module in android ipc ipc-netty ipc-jetty trevni tools protobuf thrift archetypes grpc integration-test perf mapred; do
    %pom_disable_module "$module" lang/java
done
%pom_remove_dep com.fasterxml.jackson:jackson-bom lang/java || true
%pom_change_dep :jackson-core com.fasterxml.jackson.core:jackson-core:2.14.3 lang/java/avro
%pom_change_dep :jackson-databind com.fasterxml.jackson.core:jackson-databind:2.14.3 lang/java/avro
%pom_change_dep :jackson-databind com.fasterxml.jackson.core:jackson-databind:2.14.3 lang/java/compiler
sed -i 's|<packaging>bundle</packaging>|<packaging>jar</packaging>|' \
    lang/java/avro/pom.xml lang/java/compiler/pom.xml
%pom_xpath_set pom:properties/pom:maven-plugin-plugin.version 3.9.0
%pom_xpath_set pom:properties/pom:maven-surefire-plugin.version 3.2.2
for prop in velocity.version=2.4.1 commons-text.version=1.14.0 commons-compress.version=1.28.0 tukaani.version=1.12 maven-core.version=3.9.11 ant.version=1.10.15 javacc-plugin.version=3.0.1; do
    name=${prop%%=*}
    value=${prop#*=}
    %pom_xpath_set "pom:properties/pom:${name}" "$value" lang/java
done
%pom_remove_plugin org.apache.rat:apache-rat-plugin || true
%pom_remove_plugin org.apache.maven.plugins:maven-enforcer-plugin || true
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
%pom_remove_dep org.hamcrest:hamcrest-library lang/java/avro || true
%pom_remove_dep org.mockito:mockito-core lang/java/avro || true
%pom_remove_dep org.apache.maven:maven-compat lang/java/maven-plugin || true
%pom_remove_dep org.apache.maven.plugin-testing:maven-plugin-testing-tools lang/java/maven-plugin || true
%pom_remove_dep org.apache.maven.plugin-testing:maven-plugin-testing-harness lang/java/maven-plugin || true

%build
%mvn_compat_version org.apache.avro:avro %{version}
%mvn_compat_version org.apache.avro:avro-compiler %{version}
%mvn_compat_version org.apache.avro:avro-maven-plugin %{version}
javacc_jar=$(xmvn-resolve net.java.dev.javacc:javacc)
install -d target/javacc
java -cp "$javacc_jar" javacc \
    -OUTPUT_DIRECTORY="$PWD/target/javacc" \
    lang/java/compiler/src/main/javacc/org/apache/avro/compiler/idl/idl.jj
install -pm 0644 target/javacc/*.java \
    lang/java/compiler/src/main/java/org/apache/avro/compiler/idl/
%mvn_build -j -f -- -pl :avro,:avro-compiler,:avro-maven-plugin -am \
    -Dmaven.compiler.source=8 -Dmaven.compiler.target=8

%install
# XMvn records transient generated consumer POMs that are deleted before installation.
grep -o '[^"<>]*target/consumer-[0-9][0-9]*\.pom' .xmvn-reactor 2>/dev/null | sort -u | while read -r pom; do
    if [ ! -e "$pom" ]; then
        install -D -p -m 0644 pom.xml "$pom"
    fi
done
%mvn_install

%check
jar tf lang/java/avro/target/avro-%{version}.jar | grep -Fx 'org/apache/avro/Schema.class'
jar tf lang/java/compiler/target/avro-compiler-%{version}.jar | grep -Fx 'org/apache/avro/compiler/specific/SpecificCompiler.class'
jar tf lang/java/maven-plugin/target/avro-maven-plugin-%{version}.jar | grep -Fx 'org/apache/avro/mojo/SchemaMojo.class'

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
