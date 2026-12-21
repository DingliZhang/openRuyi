# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           opentelemetry-java
Version:        1.69.1
Release:        %autorelease
Summary:        OpenTelemetry Java API, SDK and exporters
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-java
VCS:            git:https://github.com/open-telemetry/opentelemetry-java.git
#!RemoteAsset:  sha256:f03ad2cdecb92dab69a06d772c24c07f3d8a532bf86088b55a5a723873587c44
Source0:        https://codeload.github.com/open-telemetry/opentelemetry-java/tar.gz/refs/tags/v%{version}#/opentelemetry-java-v%{version}.tar.gz
#!RemoteAsset:  sha256:f187d2239e6e12a5760e67a055927232494f92fbc19ec9a12c6c3fbea016b6b6
Source1:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-context/%{version}/opentelemetry-context-%{version}.pom
#!RemoteAsset:  sha256:7a7ac4d1a5512ce333ff1adb7f6a60979a246e11b575d176a7f26b1b330612b4
Source2:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-api/%{version}/opentelemetry-api-%{version}.pom
#!RemoteAsset:  sha256:36b17c743f532896fb2463a8aa600b5901b4da8f9a9f9a2f2bf8610b312326ed
Source3:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-api-incubator/%{version}-alpha/opentelemetry-api-incubator-%{version}-alpha.pom
#!RemoteAsset:  sha256:9d67834dc6d564182fac5577463c3798fec29b609374f3952d24a903e2bcae79
Source4:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-common/%{version}/opentelemetry-sdk-common-%{version}.pom
#!RemoteAsset:  sha256:62709d5f772cda588ad459bd78f70e35463b143613326665281174f95a7fa588
Source5:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-trace/%{version}/opentelemetry-sdk-trace-%{version}.pom
#!RemoteAsset:  sha256:22411481650aa3b46108aae4471bfc5f7aaf0482c00b84d43d4ee5f254eccfe4
Source6:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-metrics/%{version}/opentelemetry-sdk-metrics-%{version}.pom
#!RemoteAsset:  sha256:5cfa051b1f43a0a250c8cd256157dc85a7a4fd41a47aef71beea692d88e266d7
Source7:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-logs/%{version}/opentelemetry-sdk-logs-%{version}.pom
#!RemoteAsset:  sha256:9f9b139bf3bf5c9566109b105021a92260e393e042e42bef816268e439426c81
Source8:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk/%{version}/opentelemetry-sdk-%{version}.pom
#!RemoteAsset:  sha256:8bf381ce6b1709138465fbb65b06e7c53083cee7451143a6dd5491e09bfc61c4
Source9:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-extension-autoconfigure-spi/%{version}/opentelemetry-sdk-extension-autoconfigure-spi-%{version}.pom
#!RemoteAsset:  sha256:af0073b104831b34c9f676a38f026508a0e4b7d98deec5a8c25658fb8d4c8466
Source10:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-extension-autoconfigure/%{version}/opentelemetry-sdk-extension-autoconfigure-%{version}.pom
#!RemoteAsset:  sha256:40f41209450c6fdde8f6c0671fd68784973ea013df2c0f836a512f5d734740bb
Source11:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-exporter-logging/%{version}/opentelemetry-exporter-logging-%{version}.pom
#!RemoteAsset:  sha256:f42c5b39eb46898f032e24b321e3626709c4f4ce00aceb707fa4163c82d627be
Source12:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-bom/%{version}/opentelemetry-bom-%{version}.pom
#!RemoteAsset:  sha256:66fa2cf139be72425ff9507afd18cc05b31ca8ef09bd5b0dbb718bdb73fcc056
Source13:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-exporter-common/%{version}/opentelemetry-exporter-common-%{version}.pom
#!RemoteAsset:  sha256:1c22d834c1cdccdb00bc523ba283e1b1e0f81e1a52a7c842429c92e520fd87ec
Source14:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-exporter-otlp-common/%{version}/opentelemetry-exporter-otlp-common-%{version}.pom
#!RemoteAsset:  sha256:0e34596b8b16f4a0643405ad507f25dfcb7f5d89012d918368dfdb664f5280af
Source15:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-exporter-sender-grpc-managed-channel/%{version}/opentelemetry-exporter-sender-grpc-managed-channel-%{version}.pom
#!RemoteAsset:  sha256:35ae0266821707fbeb19b4230d2b408d72617469163efc31c613f33a4c87947f
Source16:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-exporter-sender-jdk/%{version}/opentelemetry-exporter-sender-jdk-%{version}.pom
#!RemoteAsset:  sha256:75dc1109f5a79864925b4772154f749d83474e4cec318b130023d9dace82586f
Source17:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-exporter-otlp/%{version}/opentelemetry-exporter-otlp-%{version}.pom
Source18:       GenerateOtlpFields.java
#!RemoteAsset:  sha256:d99765d057302ace58f39ba528c25265809ae6ea7d83538c43def5264a08b967
Source19:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-testing/%{version}/opentelemetry-sdk-testing-%{version}.pom
#!RemoteAsset:  sha256:b086dc79031b01006de9dc12f77bfc5a43fe8c01fbbc045de9c217eed8427ae5
Source20:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-common/%{version}/opentelemetry-common-%{version}.pom
#!RemoteAsset:  sha256:dab27a8f4947b162e83adfd157925db65f81fbdf5b56c19c6fff06d3c098fd24
Source21:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-extension-incubator/%{version}-alpha/opentelemetry-sdk-extension-incubator-%{version}-alpha.pom
#!RemoteAsset:  sha256:3953dda17c5de800148005a5817acd1efc5272c9625a8dbc03dd11fc71f80de4
Source22:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-extension-declarative-config/%{version}-alpha/opentelemetry-sdk-extension-declarative-config-%{version}-alpha.pom
#!RemoteAsset:  sha256:63a98c0770c8b4b5fe54ada6d01db598bd0bfa4eb73e8f4135ee18e49de7df42
Source23:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-extension-declarative-config-jackson2/%{version}-alpha/opentelemetry-sdk-extension-declarative-config-jackson2-%{version}-alpha.pom
#!RemoteAsset:  sha256:1b012de67dc3ad0b3dbd501cfcaebe70b33ceda543ff52100cd82012a2ce2e40
Source24:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-extension-declarative-config-snakeyaml-engine2/%{version}-alpha/opentelemetry-sdk-extension-declarative-config-snakeyaml-engine2-%{version}-alpha.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.opentelemetry.proto:opentelemetry-proto)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires:  mvn(org.jctools:jctools-core)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.snakeyaml:snakeyaml-engine)

%description
OpenTelemetry provides Java APIs and an SDK to collect application traces,
metrics and logs. It includes context propagation, automatic configuration
and logging and OTLP exporters.

%prep
%autosetup -n %{name}-%{version}
rm -f gradle/wrapper/gradle-wrapper.jar

# Use the published Gradle module POMs in a single offline Maven build.
install -Dpm 0644 %{SOURCE12} bom/pom.xml
cp -p %{SOURCE20} common/pom.xml
cp -p %{SOURCE1} context/pom.xml
cp -p %{SOURCE2} api/all/pom.xml
cp -p %{SOURCE3} api/incubator/pom.xml
cp -p %{SOURCE4} sdk/common/pom.xml
cp -p %{SOURCE5} sdk/trace/pom.xml
cp -p %{SOURCE6} sdk/metrics/pom.xml
cp -p %{SOURCE7} sdk/logs/pom.xml
cp -p %{SOURCE8} sdk/all/pom.xml
cp -p %{SOURCE19} sdk/testing/pom.xml
cp -p %{SOURCE9} sdk-extensions/autoconfigure-spi/pom.xml
cp -p %{SOURCE21} sdk-extensions/incubator/pom.xml
cp -p %{SOURCE22} sdk-extensions/declarative-config/pom.xml
cp -p %{SOURCE23} sdk-extensions/declarative-config-jackson2/pom.xml
cp -p %{SOURCE24} sdk-extensions/declarative-config-snakeyaml-engine2/pom.xml
cp -p %{SOURCE10} sdk-extensions/autoconfigure/pom.xml
cp -p %{SOURCE11} exporters/logging/pom.xml
cp -p %{SOURCE13} exporters/common/pom.xml
cp -p %{SOURCE14} exporters/otlp/common/pom.xml
cp -p %{SOURCE15} exporters/sender/grpc-managed-channel/pom.xml
cp -p %{SOURCE16} exporters/sender/jdk/pom.xml
cp -p %{SOURCE17} exporters/otlp/all/pom.xml

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.opentelemetry</groupId>
  <artifactId>opentelemetry-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>bom</module>
    <module>common</module>
    <module>context</module>
    <module>api/all</module>
    <module>api/incubator</module>
    <module>sdk/common</module>
    <module>sdk/trace</module>
    <module>sdk/metrics</module>
    <module>sdk/logs</module>
    <module>sdk/all</module>
    <module>sdk/testing</module>
    <module>sdk-extensions/autoconfigure-spi</module>
    <module>sdk-extensions/incubator</module>
    <module>sdk-extensions/declarative-config</module>
    <module>sdk-extensions/declarative-config-jackson2</module>
    <module>sdk-extensions/declarative-config-snakeyaml-engine2</module>
    <module>sdk-extensions/autoconfigure</module>
    <module>exporters/logging</module>
    <module>exporters/common</module>
    <module>exporters/otlp/common</module>
    <module>exporters/sender/grpc-managed-channel</module>
    <module>exporters/sender/jdk</module>
    <module>exporters/otlp/all</module>
  </modules>
</project>
EOF
%mvn_package :opentelemetry-reactor __noinstall

# Restore Gradle compile-only dependencies and automatic module names.
for part in common context api/all api/incubator sdk/{common,trace,logs,metrics,all,testing} \
            sdk-extensions/{autoconfigure,autoconfigure-spi,incubator,declarative-config{,-jackson2,-snakeyaml-engine2}} \
            exporters/{logging,common,otlp/{common,all}} \
            exporters/sender/{jdk,grpc-managed-channel}; do
    %pom_add_dep com.google.code.findbugs:jsr305:any:provided "$part"
    module=$(sed -n 's/^otelJava.moduleName.set("\([^"]*\)").*/\1/p' "$part/build.gradle.kts")
    test -n "$module"
    %pom_add_plugin :maven-jar-plugin "$part" "
      <configuration>
        <archive>
          <manifestEntries>
            <Automatic-Module-Name>$module</Automatic-Module-Name>
          </manifestEntries>
        </archive>
      </configuration>"
done
# The testing module declares these as compileOnly in the Gradle build.
%pom_add_dep junit:junit:any:provided sdk/testing
%pom_add_dep org.assertj:assertj-core:any:provided sdk/testing
%pom_add_dep org.junit.jupiter:junit-jupiter-api:any:provided sdk/testing
%pom_add_dep com.google.errorprone:error_prone_annotations:any:provided context
%pom_add_dep com.fasterxml.jackson.core:jackson-databind:any:provided api/incubator
%pom_add_dep org.codehaus.mojo:animal-sniffer-annotations:any:provided sdk/metrics
for part in sdk/{trace,metrics,logs,all} sdk-extensions/{autoconfigure,autoconfigure-spi,incubator,declarative-config} \
            exporters/{logging,common,otlp/all}; do
    %pom_add_dep io.opentelemetry:opentelemetry-api-incubator:%{version}-alpha:provided "$part"
done
for part in api/all sdk/{common,trace,metrics,logs,all,testing} sdk-extensions/{autoconfigure,incubator,declarative-config} \
            exporters/{common,otlp/common}; do
    %pom_add_dep com.google.auto.value:auto-value-annotations:any:provided "$part"
    %pom_add_dep com.google.auto.value:auto-value:any:provided "$part"
    %pom_add_plugin :maven-compiler-plugin "$part" '
      <configuration>
        <annotationProcessors>
          <annotationProcessor>com.google.auto.value.processor.AutoValueProcessor</annotationProcessor>
        </annotationProcessors>
      </configuration>'
done

# Reproduce copyResourceConfiguration from declarative-config/build.gradle.kts.
config_path=src/main/java/io/opentelemetry/sdk/autoconfigure
sed 's/^package io.opentelemetry.sdk.autoconfigure;$/package io.opentelemetry.sdk.autoconfigure.declarativeconfig;/' \
    sdk-extensions/autoconfigure/$config_path/EnvironmentResource.java \
    > sdk-extensions/declarative-config/$config_path/declarativeconfig/EnvironmentResource.java

# Match the Gradle compile-only classpath for declarative configuration.
%pom_add_dep io.opentelemetry:opentelemetry-sdk-extension-declarative-config:%{version}-alpha:provided sdk-extensions/autoconfigure
%pom_add_dep io.opentelemetry:opentelemetry-sdk-extension-autoconfigure-spi:%{version}:provided sdk-extensions/{incubator,declarative-config}
%pom_xpath_set "pom:dependency/pom:scope[.='runtime']" compile sdk-extensions/declarative-config-{jackson2,snakeyaml-engine2}
%pom_xpath_set "pom:dependency[pom:artifactId='opentelemetry-sdk-extension-incubator']/pom:scope" compile sdk-extensions/declarative-config

# Use the upstream Java HTTP client and gRPC channel providers.
%pom_remove_dep :opentelemetry-exporter-sender-okhttp exporters/otlp/all
%pom_xpath_set "pom:dependency/pom:scope[.='runtime']" compile \
    exporters/sender/{jdk,grpc-managed-channel} exporters/otlp/all
for sender in jdk grpc-managed-channel; do
    %pom_add_dep io.opentelemetry:opentelemetry-exporter-sender-$sender:%{version}:runtime exporters/otlp/all
done
%pom_add_dep org.codehaus.mojo:animal-sniffer-annotations:any:provided exporters/common
%pom_add_dep com.fasterxml.jackson.core:jackson-core:any:provided exporters/{common,sender/jdk}
%pom_add_dep io.grpc:grpc-stub:any:provided exporters/{common,otlp/all}
%pom_add_dep io.opentelemetry:opentelemetry-sdk-common:%{version}:provided exporters/common
for sdk in metrics trace logs; do
    %pom_add_dep io.opentelemetry:opentelemetry-sdk-$sdk:%{version}:provided exporters/otlp/common
done
# Java 11 exposes the HTTP client and jdk.unsupported through --release.
%pom_add_plugin :maven-compiler-plugin exporters/sender/jdk '<configuration><release>11</release></configuration>'
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" \
    '<release>11</release>' exporters/common

# Use the upstream version class template without running Gradle.
mkdir -p sdk/common/src/main/java/io/opentelemetry/sdk/common/internal
sed -n '/^      package /,/^      }$/{
    s/^      //
    s/\$packageName/io.opentelemetry.sdk.common.internal/
    s/\$version/%{version}/
    p
}' buildSrc/src/main/kotlin/io/opentelemetry/gradle/OtelVersionClassPlugin.kt \
    > sdk/common/src/main/java/io/opentelemetry/sdk/common/internal/OtelVersion.java

# Keep the optimized Java 9 implementation alongside the Java 8 base.
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-compiler-plugin']" '
  <executions>
    <execution>
      <id>compile-java9</id>
      <goals><goal>compile</goal></goals>
      <configuration>
        <release>9</release>
        <compileSourceRoots>
          <compileSourceRoot>${project.basedir}/src/main/java9</compileSourceRoot>
        </compileSourceRoots>
        <multiReleaseOutput>true</multiReleaseOutput>
      </configuration>
    </execution>
  </executions>' sdk/common
%pom_xpath_inject pom:manifestEntries '<Multi-Release>true</Multi-Release>' sdk/common

# Include the upstream queue adapter and link against the system JCTools.
cp -a sdk/trace-shaded-deps/src/main/. sdk/trace/src/main/
sed -i 's/io.opentelemetry.internal.shaded.jctools/org.jctools/g' \
    sdk/trace/src/main/resources/META-INF/native-image/*/*/reflect-config.json
%pom_add_dep org.jctools:jctools-core sdk/trace

%build -p
# Generate the SDK's compact field tables from the system OTLP protocol.
java -cp "$(build-classpath opentelemetry-proto/opentelemetry-proto protobuf-java/protobuf-java)" \
    %{SOURCE18} exporters/otlp/common/src/main/java

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
