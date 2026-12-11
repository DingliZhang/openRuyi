# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global flavor @BUILD_FLAVOR@%{nil}
%global hadoop_version 3.5.0
%global jetty_version  9.4.58.v20250814
%global netty_version 4.2.4.Final
%global protobuf_version 4.34.0

%if "%{flavor}" == "ipc" || "%{flavor}" == "bindings" || "%{flavor}" == "mapred"
%global avro_flavor_suffix -%{flavor}
%endif

Name:           avro12%{?avro_flavor_suffix}
Version:        1.12.1
Release:        %autorelease
Summary:        Apache Avro Java serialization system%{?avro_flavor_suffix: (%{flavor})}
License:        Apache-2.0
URL:            https://avro.apache.org/
VCS:            git:https://github.com/apache/avro.git
#!RemoteAsset:  sha256:268e47c0850df04f952ea6fdfc3b12a8d0042124354bff6c0239be0b70016d2e
Source0:        https://archive.apache.org/dist/avro/avro-%{version}/avro-src-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(org.apache:apache:pom:35)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.tukaani:xz)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)

%if "%{flavor}" == "ipc"
BuildRequires:  mvn(io.netty:netty-buffer:%{netty_version})
BuildRequires:  mvn(io.netty:netty-handler:%{netty_version})
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.avro:avro:%{version})
BuildRequires:  mvn(org.apache.avro:avro::tests:%{version})
BuildRequires:  mvn(org.apache.avro:avro-maven-plugin:%{version})
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-util) = %{jetty_version}
%elif "%{flavor}" == "bindings"
BuildRequires:  mvn(com.google.protobuf:protobuf-java:%{protobuf_version})
BuildRequires:  mvn(io.grpc:grpc-core)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(org.apache.avro:avro:%{version})
BuildRequires:  mvn(org.apache.avro:avro-ipc:%{version})
BuildRequires:  mvn(org.apache.avro:avro-maven-plugin:%{version})
BuildRequires:  mvn(org.apache.thrift:libthrift)
%elif "%{flavor}" == "mapred"
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(net.sf.jopt-simple:jopt-simple)
BuildRequires:  mvn(org.apache.avro:avro:%{version})
BuildRequires:  mvn(org.apache.avro:avro::tests:%{version})
BuildRequires:  mvn(org.apache.avro:avro-compiler:%{version})
BuildRequires:  mvn(org.apache.avro:avro-idl:%{version})
BuildRequires:  mvn(org.apache.avro:avro-ipc:%{version})
BuildRequires:  mvn(org.apache.avro:avro-ipc::tests:%{version})
BuildRequires:  mvn(org.apache.avro:avro-ipc-jetty:%{version})
BuildRequires:  mvn(org.apache.avro:avro-maven-plugin:%{version})
BuildRequires:  mvn(org.apache.avro:trevni-core:%{version})
BuildRequires:  mvn(org.apache.avro:trevni-core::tests:%{version})
BuildRequires:  mvn(org.apache.hadoop:hadoop-client:%{hadoop_version})
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-reload4j)
%else
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(org.antlr:antlr4-maven-plugin)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-tools)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.shared:file-management)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.hamcrest:hamcrest-library)
BuildRequires:  mvn(org.mockito:mockito-core)
%endif

%description
Apache Avro is a data serialization system with a compact binary data format,
schema-based code generation, and a remote procedure call protocol.
%if "%{flavor}" == "ipc"
This package contains the Java RPC libraries and their Jetty and Netty transports.
%elif "%{flavor}" == "bindings"
This package contains the integration libraries for gRPC, Protobuf, and Thrift.
%elif "%{flavor}" == "mapred"
This package contains the Hadoop MapReduce and Trevni integrations and the
Avro command-line tools.
%else
This package contains the core library, IDL reader, compiler, Maven plugin,
and Trevni core.
%endif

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
%pom_xpath_set pom:properties/pom:maven-surefire-plugin.version 3.2.2

# Preserve OSGi bundle generation and test fixtures across the reactor builds.
%pom_disable_module perf lang/java
%pom_disable_module archetypes lang/java
%pom_disable_module interop-data-test lang/java
%if "%{flavor}" == "ipc"
for module in android avro idl compiler maven-plugin trevni tools mapred protobuf thrift grpc integration-test java17-test; do
    %pom_disable_module "$module" lang/java
done
%pom_xpath_set pom:properties/pom:jetty.version %{jetty_version} lang/java
%pom_xpath_set pom:properties/pom:netty.version %{netty_version} lang/java
%elif "%{flavor}" == "bindings"
for module in android avro idl compiler maven-plugin ipc ipc-jetty ipc-netty trevni tools mapred integration-test java17-test; do
    %pom_disable_module "$module" lang/java
done
%pom_remove_plugin :maven-enforcer-plugin lang/java/grpc lang/java/thrift
%pom_xpath_set pom:properties/pom:protobuf.version %{protobuf_version} lang/java
%elif "%{flavor}" == "mapred"
for module in android avro idl compiler maven-plugin ipc ipc-jetty ipc-netty protobuf thrift grpc integration-test java17-test; do
    %pom_disable_module "$module" lang/java
done
%pom_disable_module core lang/java/trevni
%pom_disable_module doc lang/java/trevni
%pom_remove_plugin :maven-enforcer-plugin lang/java/mapred lang/java/tools
%pom_xpath_set pom:properties/pom:hadoop.version %{hadoop_version} lang/java
%pom_change_dep :slf4j-log4j12 org.slf4j:slf4j-reload4j:2.0.17 lang/java/tools
%else
for module in ipc ipc-jetty ipc-netty tools mapred protobuf thrift grpc; do
    %pom_disable_module "$module" lang/java
done
%pom_disable_module avro lang/java/trevni
%pom_disable_module doc lang/java/trevni

# Generate the same IDL parser with the JavaCC release installed by RPM.
%pom_remove_plugin org.javacc.plugin:javacc-maven-plugin lang/java/compiler
%endif

%build -p
%mvn_compat_version 'org.apache.avro:*' %{version}
%if "%{flavor}" == "ipc" || "%{flavor}" == "bindings" || "%{flavor}" == "mapred"
%mvn_package :avro-toplevel __noinstall
%mvn_package :avro-parent __noinstall
%else
%mvn_package :avro-integration-test __noinstall
%mvn_package :avro-codegen-test __noinstall
%mvn_package :avro-test-custom-conversions __noinstall
%mvn_package :java17-test __noinstall
javacc_dir=lang/java/compiler/target/generated-sources/javacc/org/apache/avro/compiler/idl
install -d "$javacc_dir"
java -cp "$(xmvn-resolve net.java.dev.javacc:javacc)" javacc -OUTPUT_DIRECTORY="$javacc_dir" \
    lang/java/compiler/src/main/javacc/org/apache/avro/compiler/idl/idl.jj
%endif
%if "%{flavor}" == "mapred"
%mvn_package :trevni-java __noinstall
%endif

%check
%if "%{flavor}" == "ipc"
jar tf lang/java/ipc/target/avro-ipc-%{version}.jar | grep -Fx 'org/apache/avro/ipc/Transceiver.class'
jar tf lang/java/ipc-jetty/target/avro-ipc-jetty-%{version}.jar | grep -Fx 'org/apache/avro/ipc/jetty/HttpServer.class'
jar tf lang/java/ipc-netty/target/avro-ipc-netty-%{version}.jar | grep -Fx 'org/apache/avro/ipc/netty/NettyTransceiver.class'
%elif "%{flavor}" == "bindings"
jar tf lang/java/protobuf/target/avro-protobuf-%{version}.jar | grep -Fx 'org/apache/avro/protobuf/ProtobufData.class'
jar tf lang/java/thrift/target/avro-thrift-%{version}.jar | grep -Fx 'org/apache/avro/thrift/ThriftData.class'
jar tf lang/java/grpc/target/avro-grpc-%{version}.jar | grep -Fx 'org/apache/avro/grpc/AvroGrpcClient.class'
%elif "%{flavor}" == "mapred"
jar tf lang/java/mapred/target/avro-mapred-%{version}.jar | grep -Fx 'org/apache/avro/mapred/AvroJob.class'
jar tf lang/java/trevni/avro/target/trevni-avro-%{version}.jar | grep -Fx 'org/apache/trevni/avro/AvroColumnReader.class'
jar tf lang/java/tools/target/avro-tools-%{version}.jar | grep -Fx 'org/apache/avro/tool/Main.class'
test -s lang/java/tools/target/avro-tools-%{version}-nodeps.jar
%else
jar tf lang/java/avro/target/avro-%{version}.jar > avro-contents
grep -Fx 'org/apache/avro/Schema.class' avro-contents
grep -Fx 'org/apache/avro/data/Json.avsc' avro-contents
grep -Fx 'org/apache/avro/file/SnappyCodec.class' avro-contents
grep -Fx 'org/apache/avro/file/ZstandardCodec.class' avro-contents
jar tf lang/java/idl/target/avro-idl-%{version}.jar > idl-contents
grep -Fx 'org/apache/avro/idl/IdlReader.class' idl-contents
grep -Fx 'org/apache/avro/idl/IdlParser.class' idl-contents
jar tf lang/java/compiler/target/avro-compiler-%{version}.jar > compiler-contents
grep -Fx 'org/apache/avro/compiler/idl/Idl.class' compiler-contents
grep -Fx 'org/apache/avro/compiler/specific/templates/java/classic/record.vm' compiler-contents
jar tf lang/java/maven-plugin/target/avro-maven-plugin-%{version}.jar | grep -Fx 'META-INF/maven/plugin.xml'
%endif

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
