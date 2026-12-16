# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

# Beam's gRPC transport includes the system Netty JNI libraries.
%global debug_package %{nil}

Name:           apache-beam
Version:        2.54.0
Release:        %autorelease
Summary:        Java SDK and portable execution interfaces for Apache Beam
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://beam.apache.org/
VCS:            git:https://github.com/apache/beam.git
#!RemoteAsset:  sha256:6c0bf98368008a07614139134c36de4cc50fae158d02c9a5fd5c945bc8a2e25b
Source0:        https://codeload.github.com/apache/beam/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:f2ea149f0e4ae3d876e8b8c3068334076ddb8c91713615867272ac20ca605fa0
Source1:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-vendor-guava-32_1_2-jre/0.1/beam-vendor-guava-32_1_2-jre-0.1.pom
#!RemoteAsset:  sha256:7a491c38a7d4c3a6b96136de8bb5d57566116d3e7e6b64c1ce15d71f2ccf15f2
Source2:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-vendor-grpc-1_60_1/0.1/beam-vendor-grpc-1_60_1-0.1.pom
#!RemoteAsset:  sha256:6f5c6cf62a61a194e7453c174bc406281db48166c7edeae01ff658355981f0a9
Source3:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-model-pipeline/%{version}/beam-model-pipeline-%{version}.pom
#!RemoteAsset:  sha256:be021479bae5763915b8aacc2beb8fb594acbf91d557fa6935dbccd72bdbb7ea
Source4:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-model-fn-execution/%{version}/beam-model-fn-execution-%{version}.pom
#!RemoteAsset:  sha256:91cb8ad6c6a7e0d6929743416cc51c8ae376281e858a7c5c536124512de23a0c
Source5:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-model-job-management/%{version}/beam-model-job-management-%{version}.pom
#!RemoteAsset:  sha256:142a9557fcdcab2edbc6b1be90457a16387d34feceb07465062d3886e5f5d94f
Source6:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-sdks-java-core/%{version}/beam-sdks-java-core-%{version}.pom
#!RemoteAsset:  sha256:1be7ae9972db7d239ad0a897a41829d8156b654f40f87da39c555edd5c6a2d6b
Source7:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-sdks-java-extensions-avro/%{version}/beam-sdks-java-extensions-avro-%{version}.pom
#!RemoteAsset:  sha256:3007ae0d1a33fc043b97f375433cb72e0e7ffb073dbd3e93cd0802d7a07bcc3b
Source8:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-sdks-java-fn-execution/%{version}/beam-sdks-java-fn-execution-%{version}.pom
#!RemoteAsset:  sha256:de861fed7d18b80e2b3c437b69e7c9838cc9e29eb575c56cb0b8c31b1f6478d6
Source9:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-sdks-java-transform-service-launcher/%{version}/beam-sdks-java-transform-service-launcher-%{version}.pom
#!RemoteAsset:  sha256:001e62161a0dd6bcd87298fe32b0924135cfaa98e5c0fb5b27bdcb1fa8a19970
Source10:       https://maven.aliyun.com/repository/central/org/apache/beam/beam-runners-core-construction-java/%{version}/beam-runners-core-construction-java-%{version}.pom
#!RemoteAsset:  sha256:dd4f638b1c9057acffdf6b71fc56d60937b9a3214f798858a7f8af0ef1b423df
Source11:       https://maven.aliyun.com/repository/central/org/apache/beam/beam-runners-core-java/%{version}/beam-runners-core-java-%{version}.pom
#!RemoteAsset:  sha256:100c743e1391054647b70ddeb78b6ed17eead0596671e464a134710dfa671614
Source12:       https://maven.aliyun.com/repository/central/org/apache/beam/beam-sdks-java-harness/%{version}/beam-sdks-java-harness-%{version}.pom
#!RemoteAsset:  sha256:2a0bd23bdd2f4cb8a33e83d1007135e41d9551b5631074e5e3045e663556a958
Source13:       https://maven.aliyun.com/repository/central/org/apache/beam/beam-runners-java-fn-execution/%{version}/beam-runners-java-fn-execution-%{version}.pom
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  antlr4
BuildRequires:  grpc-java-compiler
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(args4j:args4j)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.github.erosb:everit-json-schema)
BuildRequires:  mvn(com.github.jbellis:jamm)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(com.google.api.grpc:proto-google-common-protos)
BuildRequires:  mvn(com.google.auto.service:auto-service)
BuildRequires:  mvn(com.google.auto.service:auto-service-annotations)
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.code.findbugs:findbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util)
BuildRequires:  mvn(io.airlift:aircompressor)
BuildRequires:  mvn(io.github.classgraph:classgraph)
BuildRequires:  mvn(io.grpc:grpc-bom:pom:)
BuildRequires:  mvn(io.grpc:grpc-inprocess)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.netty:netty-tcnative-classes)
BuildRequires:  mvn(io.netty:netty-tcnative::linux-%{_target_cpu}:)
BuildRequires:  mvn(io.netty:netty-transport-classes-epoll)
BuildRequires:  mvn(io.netty:netty-transport-native-epoll::linux-%{_target_cpu}:)
BuildRequires:  mvn(io.perfmark:perfmark-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.avro:avro)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.conscrypt:conscrypt-openjdk)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.json:json)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
BuildRequires:  protobuf-devel
Requires:       apr%{?_isa}
Requires:       libstdc++%{?_isa}
Requires:       openssl%{?_isa}

%description
Apache Beam provides a model for defining batch and streaming data processing
pipelines. This package includes its Java SDK, Avro extension, model classes,
runner core, transform launcher and portable function execution services.

%prep
%autosetup -n beam-%{version}

# Use the release POMs for the Gradle modules and build them together.
install -pm 0644 %{SOURCE1} vendor/guava-32_1_2-jre/pom.xml
install -pm 0644 %{SOURCE2} vendor/grpc-1_60_1/pom.xml
install -pm 0644 %{SOURCE3} model/pipeline/pom.xml
install -pm 0644 %{SOURCE4} model/fn-execution/pom.xml
install -pm 0644 %{SOURCE5} model/job-management/pom.xml
install -pm 0644 %{SOURCE6} sdks/java/core/pom.xml
install -pm 0644 %{SOURCE7} sdks/java/extensions/avro/pom.xml
install -pm 0644 %{SOURCE8} sdks/java/fn-execution/pom.xml
install -pm 0644 %{SOURCE9} sdks/java/transform-service/launcher/pom.xml
install -pm 0644 %{SOURCE10} runners/core-construction-java/pom.xml
install -pm 0644 %{SOURCE11} runners/core-java/pom.xml
install -pm 0644 %{SOURCE12} sdks/java/harness/pom.xml
install -pm 0644 %{SOURCE13} runners/java-fn-execution/pom.xml
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.beam</groupId>
  <artifactId>beam-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>vendor/guava-32_1_2-jre</module>
    <module>vendor/grpc-1_60_1</module>
    <module>model/pipeline</module>
    <module>model/fn-execution</module>
    <module>model/job-management</module>
    <module>sdks/java/core</module>
    <module>sdks/java/extensions/avro</module>
    <module>sdks/java/fn-execution</module>
    <module>sdks/java/transform-service/launcher</module>
    <module>runners/core-construction-java</module>
    <module>runners/core-java</module>
    <module>sdks/java/harness</module>
    <module>runners/java-fn-execution</module>
  </modules>
</project>
POM
%mvn_package :beam-reactor __noinstall

# Reproduce Beam's private namespaces using the distribution libraries.
guava=vendor/guava-32_1_2-jre
grpc=vendor/grpc-1_60_1
%pom_add_dep com.google.guava:guava "$guava" '<optional>true</optional>'
for dep in com.google.guava:guava com.google.code.gson:gson \
    com.google.protobuf:protobuf-java com.google.protobuf:protobuf-java-util \
    com.google.api.grpc:proto-google-common-protos io.grpc:grpc-protobuf \
    io.grpc:grpc-inprocess io.grpc:grpc-stub io.grpc:grpc-netty \
    io.netty:netty-transport-classes-epoll io.netty:netty-tcnative-classes io.perfmark:perfmark-api; do
    %pom_add_dep "$dep" "$grpc" '<optional>true</optional>'
done
# Linux domain sockets and TLS use architecture-specific Netty libraries.
for dep in io.netty:netty-transport-native-epoll io.netty:netty-tcnative; do
    %pom_add_dep "$dep" "$grpc" '<classifier>linux-%{_target_cpu}</classifier><optional>true</optional>'
done
%pom_change_dep :conscrypt-openjdk-uber org.conscrypt:conscrypt-openjdk "$grpc" model/{pipeline,fn-execution,job-management}
%pom_add_plugin :maven-shade-plugin "$guava" '
  <executions>
    <execution>
      <phase>package</phase>
      <goals><goal>shade</goal></goals>
      <configuration>
        <createDependencyReducedPom>false</createDependencyReducedPom>
        <artifactSet>
          <includes>
            <include>com.google.guava:*</include>
          </includes>
        </artifactSet>
        <relocations>
          <relocation>
            <pattern>com.google.common</pattern>
            <shadedPattern>org.apache.beam.vendor.guava.v32_1_2_jre.com.google.common</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.thirdparty</pattern>
            <shadedPattern>org.apache.beam.vendor.guava.v32_1_2_jre.com.google.thirdparty</shadedPattern>
          </relocation>
        </relocations>
        <transformers>
          <transformer implementation="org.apache.maven.plugins.shade.resource.ServicesResourceTransformer"/>
        </transformers>
      </configuration>
    </execution>
  </executions>'
%pom_add_plugin :maven-shade-plugin "$grpc" '
  <executions>
    <execution>
      <phase>package</phase>
      <goals><goal>shade</goal></goals>
      <configuration>
        <createDependencyReducedPom>false</createDependencyReducedPom>
        <artifactSet>
          <includes>
            <include>com.google.guava:*</include>
            <include>com.google.code.gson:gson</include>
            <include>com.google.protobuf:*</include>
            <include>com.google.api.grpc:*</include>
            <include>io.grpc:*</include>
            <include>io.netty:*</include>
            <include>io.perfmark:*</include>
          </includes>
        </artifactSet>
        <relocations>
          <relocation>
            <pattern>com.google.common</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p60p1.com.google.common</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.thirdparty</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p60p1.com.google.thirdparty</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.protobuf</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p60p1.com.google.protobuf</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.api</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p60p1.com.google.api</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.rpc</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p60p1.com.google.rpc</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.type</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p60p1.com.google.type</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.gson</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p60p1.com.google.gson</shadedPattern>
          </relocation>
          <relocation>
            <pattern>io.grpc</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p60p1.io.grpc</shadedPattern>
          </relocation>
          <relocation>
            <pattern>io.netty</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p60p1.io.netty</shadedPattern>
          </relocation>
          <relocation>
            <pattern>io.perfmark</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p60p1.io.perfmark</shadedPattern>
          </relocation>
        </relocations>
        <transformers>
          <transformer implementation="org.apache.maven.plugins.shade.resource.ServicesResourceTransformer"/>
        </transformers>
      </configuration>
    </execution>
  </executions>'

%pom_xpath_inject "pom:configuration/pom:relocations" '
  <relocation>
    <pattern>META-INF/native/libnetty</pattern>
    <shadedPattern>META-INF/native/liborg_apache_beam_vendor_grpc_v1p60p1_netty</shadedPattern>
  </relocation>' "$grpc"

# Generate model and service classes against the same Protobuf and gRPC
# implementations used in the vendor jar.
for project in model/{pipeline,fn-execution,job-management}; do
    mkdir -p "$project/src/main/java"
    protoc -I model/pipeline/src/main/proto -I model/fn-execution/src/main/proto \
        -I model/job-management/src/main/proto -I %{_includedir} \
        --grpc-java_out="$project/src/main/java" --java_out="$project/src/main/java" \
        $(find "$project/src/main/proto" -name '*.proto' | sort)
    find "$project/src/main/java" -name '*.java' -exec sed -i -E \
        's/(com\.google\.(common|protobuf)|io\.grpc)\./org.apache.beam.vendor.grpc.v1p60p1.\1./g' {} +
    %pom_add_dep javax.annotation:javax.annotation-api:any:provided "$project"
done
%pom_add_dep org.apache.beam:beam-model-pipeline:%{version} model/{fn-execution,job-management}

sdk=sdks/java/core
# The distro's Aircompressor uses the Hadoop API from hadoop-common.
%pom_change_dep :hadoop-apache2 org.apache.hadoop:hadoop-common:any:provided "$sdk"
%pom_add_dep org.antlr:antlr4-runtime "$sdk"
%pom_add_dep org.apache.commons:commons-compress "$sdk"
%pom_add_dep org.apache.commons:commons-lang3 "$sdk"
%pom_add_dep org.checkerframework:checker-qual "$sdk"
%pom_add_dep com.google.code.findbugs:jsr305:any:provided sdks/java/transform-service/launcher
# The Java harness uses only the gRPC stack from the cloud platform BOM.
%pom_change_dep com.google.cloud:libraries-bom io.grpc:grpc-bom:any sdks/java/harness

# Restore Gradle implementation and compile-only edges for the Java harness.
for dep in beam-model-fn-execution beam-runners-core-construction-java beam-runners-core-java beam-sdks-java-fn-execution; do
    %pom_add_dep "org.apache.beam:$dep:%{version}" sdks/java/harness
done
%pom_add_dep org.apache.beam:beam-sdks-java-harness:%{version}:provided runners/java-fn-execution
%pom_add_dep com.github.stephenc.jcip:jcip-annotations:any:provided runners/java-fn-execution
projects=(sdks/java/{core,extensions/avro,fn-execution,harness,transform-service/launcher} runners/{core-construction-java,core-java,java-fn-execution})
for dep in com.google.auto.value:auto-value-annotations com.google.auto.value:auto-value \
    com.google.auto.service:auto-service-annotations com.google.auto.service:auto-service \
    com.google.code.findbugs:findbugs-annotations; do
    %pom_add_dep "$dep:any:provided" "${projects[@]}"
done

# The distribution bootstrap build of Commons Compress excludes Zstandard.
# Invoke the same JNI streams directly.
sed -i -E 's/org\.apache\.commons\.compress\.compressors\.zstandard\./com.github.luben.zstd./g;
    s/ZstdCompressor(Input|Output)Stream/Zstd\1Stream/g' \
    "$sdk/src/main/java/org/apache/beam/sdk/io/Compression.java"

%pom_add_plugin :maven-compiler-plugin "${projects[@]}" '
  <configuration>
    <annotationProcessors>
      <annotationProcessor>com.google.auto.value.processor.AutoValueProcessor</annotationProcessor>
      <annotationProcessor>com.google.auto.value.processor.AutoOneOfProcessor</annotationProcessor>
      <annotationProcessor>com.google.auto.service.processor.AutoServiceProcessor</annotationProcessor>
    </annotationProcessors>
  </configuration>'

%build -p
(
    cd sdks/java/core/src/main
    antlr4 -visitor -o "$PWD/java/org/apache/beam/sdk/schemas/parser/generated" \
        -Xexact-output-dir antlr/org/apache/beam/sdk/schemas/parser/generated/FieldSpecifierNotation.g4
    for key in sdk_version docker_image_default_repo_root docker_image_default_repo_prefix; do
        value=$(sed -n "s/^$key=//p" ../../../../../gradle.properties)
        test -n "$value"
        sed -i "s|@pom.$key@|$value|g" resources/org/apache/beam/sdk/sdk.properties
    done
    sed -i 's/@pom.version@/%{version}/g' resources/org/apache/beam/sdk/sdk.properties
)

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
