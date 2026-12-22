# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

# Beam's gRPC transport includes the system Netty JNI libraries.
%global debug_package %{nil}

Name:           apache-beam
Version:        2.78.0
Release:        %autorelease
Summary:        Java SDK and portable execution interfaces for Apache Beam
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://beam.apache.org/
VCS:            git:https://github.com/apache/beam.git
#!RemoteAsset:  sha256:adf48742ece5af230a7254772178ba28c5c5bf423cc831d49bdc32a960af4d45
Source0:        https://codeload.github.com/apache/beam/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:f2ea149f0e4ae3d876e8b8c3068334076ddb8c91713615867272ac20ca605fa0
Source1:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-vendor-guava-32_1_2-jre/0.1/beam-vendor-guava-32_1_2-jre-0.1.pom
#!RemoteAsset:  sha256:fb3afa4af3a6c0755fe8bc4c9e5c57375bfd420f460d696d551ae0b8d752dd3a
Source2:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-vendor-grpc-1_69_0/0.1/beam-vendor-grpc-1_69_0-0.1.pom
#!RemoteAsset:  sha256:e3546491e63e81e2bfaa8b4773399dfd0505f0f985aa6bb7284b3a98021974c9
Source3:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-model-pipeline/%{version}/beam-model-pipeline-%{version}.pom
#!RemoteAsset:  sha256:861e5359e7118f74515589ccacc3c27c09e118bf73247217115b57c475fba286
Source4:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-model-fn-execution/%{version}/beam-model-fn-execution-%{version}.pom
#!RemoteAsset:  sha256:975eff960966cbefbefb9374c261c07a50e7388a5a7ea96e639bbb9a06394f44
Source5:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-model-job-management/%{version}/beam-model-job-management-%{version}.pom
#!RemoteAsset:  sha256:cfeb6a1baee30d53d281b5c109650df852b1a7d551c957f8241ab52f628ed04f
Source6:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-sdks-java-core/%{version}/beam-sdks-java-core-%{version}.pom
#!RemoteAsset:  sha256:0f0ad1631ece66b15e05046fd65cd811ec1a2c337b56aaa3a19ac74b894662cd
Source7:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-sdks-java-extensions-avro/%{version}/beam-sdks-java-extensions-avro-%{version}.pom
#!RemoteAsset:  sha256:9aee6fefd5259b138c901fc2159a7703eba92c3dda9f7fac5538e67039b41a2f
Source8:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-sdks-java-transform-service-launcher/%{version}/beam-sdks-java-transform-service-launcher-%{version}.pom
#!RemoteAsset:  sha256:45947efc45fa17acda5dcad072890e7598f6affd87268be9beca78a053a2a4f4
Source9:        https://maven.aliyun.com/repository/central/org/apache/beam/beam-runners-core-java/%{version}/beam-runners-core-java-%{version}.pom
#!RemoteAsset:  sha256:261150223caed8cf88450d8264de0ede86972ecdb3fb4942aa6debd705b06c4e
Source10:       https://maven.aliyun.com/repository/central/org/apache/beam/beam-sdks-java-harness/%{version}/beam-sdks-java-harness-%{version}.pom
#!RemoteAsset:  sha256:07ca01cbec7ded1232704b9c1d80f86e726feb4833189d2ec467711033b8151b
Source11:       https://maven.aliyun.com/repository/central/org/apache/beam/beam-runners-java-fn-execution/%{version}/beam-runners-java-fn-execution-%{version}.pom
# Keep runtime classpath scanning with ClassGraph 6.
Patch2000:      2000-beam-classgraph6.patch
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
BuildRequires:  mvn(io.github.classgraph:classgraph) >= 6
BuildRequires:  mvn(io.grpc:grpc-bom:pom:)
BuildRequires:  mvn(io.grpc:grpc-inprocess)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-bom:pom:)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-context)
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
BuildRequires:  mvn(org.yaml:snakeyaml)
BuildRequires:  protobuf-devel
Requires:       apr%{?_isa}
Requires:       libstdc++%{?_isa}
Requires:       openssl%{?_isa}

%description
Apache Beam provides a model for defining batch and streaming data processing
pipelines. This package includes its Java SDK, Avro extension, model classes,
runner core, transform launcher and portable function execution services.

%prep
%autosetup -n beam-%{version} -p1

# Use the release POMs for the Gradle modules and build them together.
install -pm 0644 %{SOURCE1} vendor/guava-32_1_2-jre/pom.xml
install -pm 0644 %{SOURCE2} vendor/grpc-1_69_0/pom.xml
install -pm 0644 %{SOURCE3} model/pipeline/pom.xml
install -pm 0644 %{SOURCE4} model/fn-execution/pom.xml
install -pm 0644 %{SOURCE5} model/job-management/pom.xml
install -pm 0644 %{SOURCE6} sdks/java/core/pom.xml
install -pm 0644 %{SOURCE7} sdks/java/extensions/avro/pom.xml
install -pm 0644 %{SOURCE8} sdks/java/transform-service/launcher/pom.xml
install -pm 0644 %{SOURCE9} runners/core-java/pom.xml
install -pm 0644 %{SOURCE10} sdks/java/harness/pom.xml
install -pm 0644 %{SOURCE11} runners/java-fn-execution/pom.xml
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.beam</groupId>
  <artifactId>beam-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>vendor/guava-32_1_2-jre</module>
    <module>vendor/grpc-1_69_0</module>
    <module>model/pipeline</module>
    <module>model/fn-execution</module>
    <module>model/job-management</module>
    <module>sdks/java/core</module>
    <module>sdks/java/extensions/avro</module>
    <module>sdks/java/transform-service/launcher</module>
    <module>runners/core-java</module>
    <module>sdks/java/harness</module>
    <module>runners/java-fn-execution</module>
  </modules>
</project>
POM
%mvn_package :beam-reactor __noinstall

# Reproduce Beam's private namespaces using the distribution libraries.
guava=vendor/guava-32_1_2-jre
grpc=vendor/grpc-1_69_0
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
            <shadedPattern>org.apache.beam.vendor.grpc.v1p69p0.com.google.common</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.thirdparty</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p69p0.com.google.thirdparty</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.protobuf</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p69p0.com.google.protobuf</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.api</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p69p0.com.google.api</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.rpc</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p69p0.com.google.rpc</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.type</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p69p0.com.google.type</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.gson</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p69p0.com.google.gson</shadedPattern>
          </relocation>
          <relocation>
            <pattern>io.grpc</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p69p0.io.grpc</shadedPattern>
          </relocation>
          <relocation>
            <pattern>io.netty</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p69p0.io.netty</shadedPattern>
          </relocation>
          <relocation>
            <pattern>io.perfmark</pattern>
            <shadedPattern>org.apache.beam.vendor.grpc.v1p69p0.io.perfmark</shadedPattern>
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
    <shadedPattern>META-INF/native/liborg_apache_beam_vendor_grpc_v1p69p0_netty</shadedPattern>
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
        's/(com\.google\.(common|protobuf)|io\.grpc)\./org.apache.beam.vendor.grpc.v1p69p0.\1./g' {} +
    %pom_add_dep javax.annotation:javax.annotation-api:any:provided "$project"
done
%pom_add_dep org.apache.beam:beam-model-pipeline:%{version} model/{fn-execution,job-management}

sdk=sdks/java/core
# The SDK imports only opentelemetry-api and opentelemetry-context.
%pom_change_dep io.opentelemetry:opentelemetry-bom-alpha :opentelemetry-bom:any "$sdk"
# The distro's Aircompressor uses the Hadoop API from hadoop-common.
%pom_change_dep :hadoop-apache2 org.apache.hadoop:hadoop-common:any:provided "$sdk"
%pom_add_dep org.antlr:antlr4-runtime "$sdk"
# The Gradle build bundles these libraries into the SDK instead of
# exporting them through the published POM.
%pom_add_dep com.github.erosb:everit-json-schema "$sdk"
%pom_add_dep org.yaml:snakeyaml "$sdk"
%pom_add_dep org.checkerframework:checker-qual "$sdk"
%pom_add_dep com.google.code.findbugs:jsr305:any:provided sdks/java/transform-service/launcher
# The Java harness uses only the gRPC stack from the cloud platform BOM.
%pom_change_dep com.google.cloud:libraries-bom io.grpc:grpc-bom:any sdks/java/harness

# Restore Gradle implementation and compile-only edges for the Java harness.
for dep in beam-model-fn-execution beam-runners-core-java; do
    %pom_add_dep "org.apache.beam:$dep:%{version}" sdks/java/harness
done
%pom_add_dep org.apache.beam:beam-sdks-java-harness:%{version}:provided runners/java-fn-execution
%pom_add_dep com.github.stephenc.jcip:jcip-annotations:any:provided runners/java-fn-execution
projects=(sdks/java/{core,extensions/avro,harness,transform-service/launcher} runners/{core-java,java-fn-execution})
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
