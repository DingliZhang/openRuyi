# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hadoop_version 3.5.0
%global jetty_version  9.4.58.v20250814
%global netty_version 4.2.7.Final

Name:           avro12
Version:        1.12.1
Release:        %autorelease
Summary:        Apache Avro Java serialization system
License:        Apache-2.0
URL:            https://avro.apache.org/
VCS:            git:https://github.com/apache/avro.git
#!RemoteAsset:  sha256:268e47c0850df04f952ea6fdfc3b12a8d0042124354bff6c0239be0b70016d2e
Source0:        https://archive.apache.org/dist/avro/avro-%{version}/avro-src-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(io.grpc:grpc-core)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.netty:netty-buffer:%{netty_version})
BuildRequires:  mvn(io.netty:netty-handler:%{netty_version})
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
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-tools)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.shared:file-management)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.apache:apache:pom:35)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util)
BuildRequires:  mvn(org.hamcrest:hamcrest-library)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-reload4j)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.tukaani:xz)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)

%description
Apache Avro is a data serialization system with a compact binary data format,
schema-based code generation, and a remote procedure call protocol.

%package -n avro12-ipc
Summary:        Apache Avro RPC libraries and transports

%description -n avro12-ipc
Java RPC support for Avro with Jetty and Netty transports.

%package -n avro12-bindings
Summary:        Apache Avro bindings for gRPC, Protobuf and Thrift

%description -n avro12-bindings
Libraries to integrate Avro with gRPC, Protobuf and Thrift.

%package mapred
Summary:        Apache Avro MapReduce integration and command-line tools

%description mapred
Integration with Hadoop MapReduce and Trevni, and the Avro command-line tools.

%prep
%autosetup -n avro-src-%{version}

# Avoid build cache, release, formatting, and audit plugins in the RPM build.
rm -f .mvn/extensions.xml
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :maven-checkstyle-plugin lang/java
%pom_remove_plugin :spotless-maven-plugin lang/java
%pom_remove_plugin :cyclonedx-maven-plugin lang/java

# Preserve OSGi bundle generation and test fixtures across the reactor builds.
%pom_disable_module perf lang/java
%pom_disable_module archetypes lang/java
%pom_disable_module interop-data-test lang/java
%pom_xpath_set pom:properties/pom:jetty.version %{jetty_version} lang/java
%pom_xpath_set pom:properties/pom:netty.version %{netty_version} lang/java
%pom_remove_plugin :maven-enforcer-plugin lang/java/grpc lang/java/thrift
protobuf_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(com.google.protobuf:protobuf-java)')"
%pom_xpath_set pom:properties/pom:protobuf.version "$protobuf_version" lang/java
%pom_disable_module doc lang/java/trevni
%pom_remove_plugin :maven-enforcer-plugin lang/java/mapred lang/java/tools
%pom_xpath_set pom:properties/pom:hadoop.version %{hadoop_version} lang/java
%pom_change_dep :slf4j-log4j12 org.slf4j:slf4j-reload4j:2.0.17 lang/java/tools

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
%mvn_package :avro:jar:tests: __default
%mvn_package :trevni-core:jar:tests: __default
%mvn_package :avro-integration-test __noinstall
%mvn_package :avro-codegen-test __noinstall
%mvn_package :avro-test-custom-conversions __noinstall
%mvn_package :java17-test __noinstall
javacc_dir=lang/java/compiler/target/generated-sources/javacc/org/apache/avro/compiler/idl
install -d "$javacc_dir"
java -cp "$(xmvn-resolve net.java.dev.javacc:javacc)" javacc -OUTPUT_DIRECTORY="$javacc_dir" \
    lang/java/compiler/src/main/javacc/org/apache/avro/compiler/idl/idl.jj

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%files -n avro12-ipc -f .mfiles-ipc
%license LICENSE.txt NOTICE.txt

%files -n avro12-bindings -f .mfiles-bindings
%license LICENSE.txt NOTICE.txt

%files mapred -f .mfiles-mapred
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
