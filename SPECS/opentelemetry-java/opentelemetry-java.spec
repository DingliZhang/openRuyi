# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           opentelemetry-java
Version:        1.49.0
Release:        %autorelease
Summary:        OpenTelemetry Java API, SDK and exporters
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-java
VCS:            git:https://github.com/open-telemetry/opentelemetry-java.git
#!RemoteAsset:  sha256:b536b850362eb8cd8a3aa164761805c32109ebc26651ee177339b8e984526e3a
Source0:        https://codeload.github.com/open-telemetry/opentelemetry-java/tar.gz/refs/tags/v%{version}#/opentelemetry-java-v%{version}.tar.gz
#!RemoteAsset:  sha256:ebd158d5705d4deea64535b053798d55b5bb5457bd454c60f4ecdaf194fa1438
Source1:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-context/%{version}/opentelemetry-context-%{version}.pom
#!RemoteAsset:  sha256:e5cff031378993faf140905623e3e385bdda82de064add37bf3131c748574462
Source2:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-api/%{version}/opentelemetry-api-%{version}.pom
#!RemoteAsset:  sha256:29fc2e2e049bc708581fa51b7e67cfb7e8fa4256c4cc6f453c2172b39565e920
Source3:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-api-incubator/%{version}-alpha/opentelemetry-api-incubator-%{version}-alpha.pom
#!RemoteAsset:  sha256:94c69d90b7f7b46e06e055a8d309453b7402044de27d07d45043798a801e9336
Source4:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-common/%{version}/opentelemetry-sdk-common-%{version}.pom
#!RemoteAsset:  sha256:12f21d697cec02ab442ee034a078d02a40ad294613ec5a2f104648ad7065b70f
Source5:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-trace/%{version}/opentelemetry-sdk-trace-%{version}.pom
#!RemoteAsset:  sha256:73f8e09123157fc9a810ef8174a1bf7a1e2ee26620c54120531e417caf88dd22
Source6:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-metrics/%{version}/opentelemetry-sdk-metrics-%{version}.pom
#!RemoteAsset:  sha256:930c59117757c55911b3a316f4be4340e19290b8db056d6919e6201aa28f97df
Source7:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-logs/%{version}/opentelemetry-sdk-logs-%{version}.pom
#!RemoteAsset:  sha256:2a9454893046a2b6c843fee1c7b919a92f4b12fd5378454a3ecc0cd83960b0b4
Source8:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk/%{version}/opentelemetry-sdk-%{version}.pom
#!RemoteAsset:  sha256:78df259bf89e47ab84c52fb6937248540bc413a7f0f479bcdfe46b5c76897494
Source9:        https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-extension-autoconfigure-spi/%{version}/opentelemetry-sdk-extension-autoconfigure-spi-%{version}.pom
#!RemoteAsset:  sha256:56a9a0a0de18c66a1de0a5899d44dfc726b8bcb92c24f3e9ce3f72928f3fb8f0
Source10:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-sdk-extension-autoconfigure/%{version}/opentelemetry-sdk-extension-autoconfigure-%{version}.pom
#!RemoteAsset:  sha256:4cf4cd632219590314701062ac3dfaf7d4d5e5f379a886d891cba4fd0b36edc2
Source11:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-exporter-logging/%{version}/opentelemetry-exporter-logging-%{version}.pom
#!RemoteAsset:  sha256:44fcba73912b950d3ec88129e38e03c181b975f5b5ee73d7bab7866a4b376c50
Source12:       https://maven.aliyun.com/repository/central/io/opentelemetry/opentelemetry-bom/%{version}/opentelemetry-bom-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -f -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires:  mvn(org.jctools:jctools-core)

%description
OpenTelemetry provides Java APIs and an SDK to collect application traces,
metrics and logs. It includes context propagation, automatic configuration
and logging exporters.

%prep
%autosetup -n %{name}-%{version}
rm -f gradle/wrapper/gradle-wrapper.jar

# Use the published Gradle module POMs in a single offline Maven build.
install -Dpm 0644 %{SOURCE12} bom/pom.xml
cp -p %{SOURCE1} context/pom.xml
cp -p %{SOURCE2} api/all/pom.xml
cp -p %{SOURCE3} api/incubator/pom.xml
cp -p %{SOURCE4} sdk/common/pom.xml
cp -p %{SOURCE5} sdk/trace/pom.xml
cp -p %{SOURCE6} sdk/metrics/pom.xml
cp -p %{SOURCE7} sdk/logs/pom.xml
cp -p %{SOURCE8} sdk/all/pom.xml
cp -p %{SOURCE9} sdk-extensions/autoconfigure-spi/pom.xml
cp -p %{SOURCE10} sdk-extensions/autoconfigure/pom.xml
cp -p %{SOURCE11} exporters/logging/pom.xml

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.opentelemetry</groupId>
  <artifactId>opentelemetry-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>bom</module>
    <module>context</module>
    <module>api/all</module>
    <module>api/incubator</module>
    <module>sdk/common</module>
    <module>sdk/trace</module>
    <module>sdk/metrics</module>
    <module>sdk/logs</module>
    <module>sdk/all</module>
    <module>sdk-extensions/autoconfigure-spi</module>
    <module>sdk-extensions/autoconfigure</module>
    <module>exporters/logging</module>
  </modules>
</project>
EOF
%mvn_package :opentelemetry-reactor __noinstall

# Restore Gradle compile-only dependencies and automatic module names.
for part in context api/all api/incubator sdk/{common,trace,logs,metrics,all} \
            sdk-extensions/autoconfigure{,-spi} exporters/logging; do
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
%pom_add_dep com.google.errorprone:error_prone_annotations:any:provided context
%pom_add_dep org.codehaus.mojo:animal-sniffer-annotations:any:provided sdk/metrics
%pom_xpath_set "pom:dependency/pom:scope[.='runtime']" compile exporters/logging
for part in sdk/{trace,metrics,logs} sdk-extensions/autoconfigure{,-spi} exporters/logging; do
    %pom_add_dep io.opentelemetry:opentelemetry-api-incubator:%{version}-alpha:provided "$part"
done
for part in api/all sdk/{common,trace,metrics,logs,all} sdk-extensions/autoconfigure; do
    %pom_add_dep com.google.auto.value:auto-value-annotations:any:provided "$part"
    %pom_add_dep com.google.auto.value:auto-value:any:provided "$part"
    %pom_add_plugin :maven-compiler-plugin "$part" '
      <configuration>
        <annotationProcessors>
          <annotationProcessor>com.google.auto.value.processor.AutoValueProcessor</annotationProcessor>
        </annotationProcessors>
      </configuration>'
done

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

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
