# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The tools manifest uses Netty classifiers for this architecture.
# All native code remains in the distribution JNI packages.
%global debug_package %{nil}

Name:           avro
Version:        1.12.1
Release:        %autorelease
Summary:        Apache Avro Java serialization system
License:        Apache-2.0
URL:            https://avro.apache.org/
VCS:            git:https://github.com/apache/avro.git
#!RemoteAsset:  sha256:268e47c0850df04f952ea6fdfc3b12a8d0042124354bff6c0239be0b70016d2e
Source0:        https://archive.apache.org/dist/avro/avro-%{version}/avro-src-%{version}.tar.gz
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(io.grpc:grpc-core)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport-native-epoll::linux-%{_target_cpu}:)
BuildRequires:  mvn(io.netty:netty-transport-native-io_uring::linux-%{_target_cpu}:)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(net.sf.jopt-simple:jopt-simple)
BuildRequires:  mvn(org.antlr:antlr4-maven-plugin)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client)
BuildRequires:  mvn(org.apache.maven.archetype:archetype-packaging)
BuildRequires:  mvn(org.apache.maven.plugins:maven-archetype-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.shared:file-management)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.apache:apache:pom:35)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.slf4j:slf4j-reload4j:2)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.tukaani:xz)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)

%description
Apache Avro is a data serialization system with a compact binary data format,
schema-based code generation, and a remote procedure call protocol.
The service archetype creates a Maven project for an Avro RPC service.

%package ipc
BuildArch:      noarch
Summary:        Apache Avro RPC libraries and transports

%description ipc
Java RPC support for Avro with Jetty and Netty transports.

%package bindings
BuildArch:      noarch
Summary:        Apache Avro bindings for gRPC, Protobuf and Thrift

%description bindings
Libraries to integrate Avro with gRPC, Protobuf and Thrift.

%package mapred
Summary:        Apache Avro MapReduce integration and command-line tools
Requires:       mvn(io.netty:netty-transport-native-epoll::linux-%{_target_cpu}:)
Requires:       mvn(io.netty:netty-transport-native-io_uring::linux-%{_target_cpu}:)

%description mapred
Integration with Hadoop MapReduce and Trevni, and the Avro command-line tools.

%prep
%autosetup -n avro-src-%{version}

# Avoid build cache, release, formatting, and audit plugins in the RPM build.
rm -f .mvn/extensions.xml
%pom_remove_plugin :maven-enforcer-plugin
# The project already targets Java 11 with --release. Use the distribution compiler.
%pom_remove_plugin :maven-toolchains-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :maven-checkstyle-plugin lang/java
%pom_remove_plugin :spotless-maven-plugin lang/java
%pom_remove_plugin :cyclonedx-maven-plugin lang/java

# Build the Java libraries and tools without the test projects.
%pom_disable_module perf lang/java
%pom_disable_module interop-data-test lang/java
%pom_disable_module integration-test lang/java
%pom_disable_module java17-test lang/java
%pom_remove_plugin :maven-invoker-plugin lang/java/avro
# The tools use Trevni classes from the two main artifacts.
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:classifier='tests' and starts-with(pom:artifactId, 'trevni-')]" lang/java/tools
%pom_remove_plugin :maven-enforcer-plugin lang/java/grpc lang/java/thrift
%pom_disable_module doc lang/java/trevni
%pom_remove_plugin :maven-enforcer-plugin lang/java/mapred lang/java/tools lang/java/trevni/avro
# Select the ServiceLoader provider that implements the SLF4J 2 API.
%pom_xpath_set pom:properties/pom:slf4j.version 2 lang/java
%pom_change_dep :slf4j-log4j12 org.slf4j:slf4j-reload4j:2 lang/java/tools

# The executable JAR needs the system JNI resources on its class path.
# Avoid copying native binaries from transitive dependencies into the JAR.
natives=$(xmvn-resolve org.xerial.snappy:snappy-java com.github.luben:zstd-jni \
    io.netty:netty-transport-native-epoll:jar:linux-%{_target_cpu}: \
    io.netty:netty-transport-native-io_uring:jar:linux-%{_target_cpu}: \
    | sed 's|^|file:|' | paste -sd ' ')
%pom_xpath_inject "pom:filter[pom:artifact='*:*']/pom:excludes" \
    '<exclude>**/*.so</exclude>' lang/java/tools
%pom_xpath_inject pom:transformer/pom:manifestEntries \
    "<Class-Path>$natives</Class-Path>" lang/java/tools

# Generate the same IDL parser with the JavaCC release installed by RPM.
%pom_remove_plugin org.javacc.plugin:javacc-maven-plugin lang/java/compiler

%build -p
%mvn_package ':avro-ipc*' ipc
%mvn_package :avro-grpc bindings
%mvn_package :avro-protobuf bindings
%mvn_package :avro-thrift bindings
%mvn_package :avro-mapred mapred
%mvn_package :trevni-avro mapred
%mvn_package :avro-tools mapred
javacc_dir=lang/java/compiler/target/generated-sources/javacc/org/apache/avro/compiler/idl
install -d "$javacc_dir"
java -cp "$(xmvn-resolve net.java.dev.javacc:javacc)" javacc -OUTPUT_DIRECTORY="$javacc_dir" \
    lang/java/compiler/src/main/javacc/org/apache/avro/compiler/idl/idl.jj

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%files ipc -f .mfiles-ipc
%license LICENSE.txt NOTICE.txt

%files bindings -f .mfiles-bindings
%license LICENSE.txt NOTICE.txt

%files mapred -f .mfiles-mapred
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
