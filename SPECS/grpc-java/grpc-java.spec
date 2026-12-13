# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global census_version 0.31.1

Name:           grpc-java
Version:        1.76.0
Release:        %autorelease
Summary:        Java libraries and protocol compiler plugin for gRPC
License:        Apache-2.0
URL:            https://grpc.io/
VCS:            git:https://github.com/grpc/grpc-java.git
#!RemoteAsset:  sha256:8c7ec45c35b0956044041799f7a028ccf76eb6c1fc8bde7bb3fcd8d896eb7b70
Source0:        https://codeload.github.com/grpc/grpc-java/tar.gz/refs/tags/v%{version}#/grpc-java-v%{version}.tar.gz
# OpenCensus requires grpc-context. The gRPC builders in turn test both
# Census interceptors and their real statistics implementation.
#!RemoteAsset:  sha256:d49942222b452ae295291ae95a084240045b8c84222c8a0ee68800ae15a1e9a3
Source1:        https://codeload.github.com/census-instrumentation/opencensus-java/tar.gz/refs/tags/v%{census_version}#/opencensus-java-v%{census_version}.tar.gz
#!RemoteAsset:  sha256:b1cac581d3bf7b0acce8602d0db5c5a6332bded4147358a2da9cf55324df89d7
Source2:        https://maven.aliyun.com/repository/central/io/grpc/grpc-api/%{version}/grpc-api-%{version}.pom
#!RemoteAsset:  sha256:c39549ca82653e45bf79ea7da426140ecaf569bcff18aff282d97127369dcd8f
Source3:        https://maven.aliyun.com/repository/central/io/grpc/grpc-context/%{version}/grpc-context-%{version}.pom
#!RemoteAsset:  sha256:ab0db844a729b1ae6820a7cd60a451f586967ff003f565c99ed2477ff2d95551
Source4:        https://maven.aliyun.com/repository/central/io/grpc/grpc-core/%{version}/grpc-core-%{version}.pom
#!RemoteAsset:  sha256:e07194b4a678d681e93cf363c33832994038ecd9c04a968466e1e56c5b6d4526
Source5:        https://maven.aliyun.com/repository/central/io/grpc/grpc-stub/%{version}/grpc-stub-%{version}.pom
#!RemoteAsset:  sha256:9f053be1d906499cda912fa884ea02e4e1d7981c09cf4d67864c99bef408bf01
Source6:        https://maven.aliyun.com/repository/central/io/grpc/grpc-util/%{version}/grpc-util-%{version}.pom
#!RemoteAsset:  sha256:b55e9121ace984aebc7702bce7f7ee7bbbd54499db9acb236f1f326d81aaaf4f
Source7:        https://maven.aliyun.com/repository/central/io/grpc/grpc-inprocess/%{version}/grpc-inprocess-%{version}.pom
#!RemoteAsset:  sha256:d6217bc131c3fec0c1e5d0b09f1506a4af5be79994e0a012f845f540a4e17d72
Source8:        https://maven.aliyun.com/repository/central/io/grpc/grpc-protobuf-lite/%{version}/grpc-protobuf-lite-%{version}.pom
#!RemoteAsset:  sha256:7a891dcd958e0329a4192849353f2104e230a4be6020b66f9167e39c22abd799
Source9:        https://maven.aliyun.com/repository/central/io/grpc/grpc-protobuf/%{version}/grpc-protobuf-%{version}.pom
#!RemoteAsset:  sha256:5be298929cdb4765dc523258659db50c90129be87a2fc0363c30c48e282e7207
Source10:       https://maven.aliyun.com/repository/central/io/grpc/grpc-testing/%{version}/grpc-testing-%{version}.pom
#!RemoteAsset:  sha256:1c6c7e726926640583e92ffd858b641b68b648383cc6785445b47901a5829208
Source11:       https://maven.aliyun.com/repository/central/io/grpc/grpc-census/%{version}/grpc-census-%{version}.pom
#!RemoteAsset:  sha256:d8c7dcb73d96ad4e548e733bf33bbcdcbb5c677fe362f5328aae65a67b2e7d56
Source12:       https://maven.aliyun.com/repository/central/io/grpc/grpc-bom/%{version}/grpc-bom-%{version}.pom
#!RemoteAsset:  sha256:556f427e12090efb36a6087f7410abfe45de10107292d96fa63e4175174ecb76
Source13:       https://maven.aliyun.com/repository/central/io/opencensus/opencensus-api/%{census_version}/opencensus-api-%{census_version}.pom
#!RemoteAsset:  sha256:71ff8815a74fa5384349b09171950d21228ff95e76fc83bd18844684e3a117bb
Source14:       https://maven.aliyun.com/repository/central/io/opencensus/opencensus-contrib-grpc-metrics/%{census_version}/opencensus-contrib-grpc-metrics-%{census_version}.pom
#!RemoteAsset:  sha256:ce1ee7e058cd36661ddf93022fcccec0e6c39c3de64f69039a96f916bb90e33c
Source15:       https://maven.aliyun.com/repository/central/io/opencensus/opencensus-testing/%{census_version}/opencensus-testing-%{census_version}.pom
#!RemoteAsset:  sha256:7a9ee7e6231f98a1a745d11b4a23427e080fd796075c7c2bd96a78c819ef05e1
Source16:       https://maven.aliyun.com/repository/central/io/opencensus/opencensus-impl-core/%{census_version}/opencensus-impl-core-%{census_version}.pom
#!RemoteAsset:  sha256:e9c63123840846d18951d3650e9672f1043a4a6f5ad597c50dfca6d794c27aca
Source17:       https://maven.aliyun.com/repository/central/io/opencensus/opencensus-impl/%{census_version}/opencensus-impl-%{census_version}.pom
#!RemoteAsset:  sha256:ebe22c422217d662c7cee99476f0b52c80577ed445786ac299251befaa4c075b
Source18:       https://maven.aliyun.com/repository/central/io/opencensus/opencensus-contrib-http-util/%{census_version}/opencensus-contrib-http-util-%{census_version}.pom
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8 -DargLine=-XX:ActiveProcessorCount=4

BuildRequires:  gcc-c++
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  protobuf-devel
BuildRequires:  pkgconfig(protobuf)
BuildRequires:  mvn(com.google.api.grpc:proto-google-common-protos)
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.guava:guava-testlib)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.truth:truth)
BuildRequires:  mvn(com.lmax:disruptor)
BuildRequires:  mvn(io.perfmark:perfmark-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires:  mvn(org.mockito:mockito-core)

%description
The gRPC framework provides streaming RPCs, deadlines, cancellation and
flow control. These modules supply the Java API, core, in-process transport,
protocol buffer bindings and the Java code generator for protoc.

%package libs
Summary:        Java gRPC API, core and in-process transport
BuildArch:      noarch

%description libs
Core libraries for Java RPC clients and servers, with protocol buffer
marshalling, generated stub support and an in-process transport.

%package compiler
Summary:        Protocol buffer compiler plugin for Java gRPC services

%description compiler
This plugin generates client and server stubs for Java from protocol
buffer service declarations.

%package testing
Summary:        Java gRPC test fixtures
BuildArch:      noarch

%description testing
Rules and helpers for testing gRPC services and clients with JUnit.

%package census
Summary:        OpenCensus monitoring for Java gRPC
BuildArch:      noarch

%description census
Interceptors to record RPC statistics and distributed tracing events
through the OpenCensus API.

%global grpc_version %{version}

%package -n opencensus-java
Version:        %{census_version}
Summary:        OpenCensus API and gRPC metrics definitions for Java
BuildArch:      noarch

%description -n opencensus-java
Java interfaces for collecting traces and metrics, with the shared
metric definitions for gRPC.

%package -n opencensus-java-impl
Version:        %{census_version}
Summary:        OpenCensus implementation for Java
BuildArch:      noarch

%description -n opencensus-java-impl
Storage, event processing and aggregation for OpenCensus traces and metrics.

%package -n opencensus-java-testing
Version:        %{census_version}
Summary:        OpenCensus testing utilities for Java
BuildArch:      noarch

%description -n opencensus-java-testing
Test helpers for instrumented Java applications.

%prep
%autosetup -n %{name}-%{grpc_version} -a 1
mv opencensus-java-%{census_version} opencensus
find . -name '*.jar' -delete

# Use the Gradle publications for dependency metadata. Context has been
# part of the API jar in this release. Keep the forwarding POM as well.
cp -p %{SOURCE2} api/pom.xml
cp -p %{SOURCE3} context/pom.xml
cp -p %{SOURCE4} core/pom.xml
cp -p %{SOURCE5} stub/pom.xml
cp -p %{SOURCE6} util/pom.xml
cp -p %{SOURCE7} inprocess/pom.xml
cp -p %{SOURCE8} protobuf-lite/pom.xml
cp -p %{SOURCE9} protobuf/pom.xml
cp -p %{SOURCE10} testing/pom.xml
cp -p %{SOURCE11} census/pom.xml
cp -p %{SOURCE12} bom/pom.xml
cp -p %{SOURCE13} opencensus/api/pom.xml
cp -p %{SOURCE14} opencensus/contrib/grpc_metrics/pom.xml
cp -p %{SOURCE15} opencensus/testing/pom.xml
cp -p %{SOURCE16} opencensus/impl_core/pom.xml
cp -p %{SOURCE17} opencensus/impl/pom.xml
cp -p %{SOURCE18} opencensus/contrib/http_util/pom.xml
cp -a api/src/context/java/. api/src/main/java/
mkdir tests
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.grpc</groupId>
  <artifactId>grpc-reactor</artifactId>
  <version>%{grpc_version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>bom</module>
    <module>api</module>
    <module>context</module>
    <module>opencensus/api</module>
    <module>opencensus/testing</module>
    <module>opencensus/impl_core</module>
    <module>opencensus/impl</module>
    <module>opencensus/contrib/grpc_metrics</module>
    <module>opencensus/contrib/http_util</module>
    <module>core</module>
    <module>inprocess</module>
    <module>stub</module>
    <module>util</module>
    <module>protobuf-lite</module>
    <module>protobuf</module>
    <module>testing</module>
    <module>census</module>
    <module>tests</module>
  </modules>
</project>
POM
%mvn_package :grpc-reactor __noinstall
%mvn_package :grpc-tests __noinstall
%mvn_package :grpc-testing grpc-java-testing
%mvn_package :grpc-census grpc-java-census
%mvn_package :grpc-* grpc-java-libs
%mvn_package :opencensus-testing opencensus-java-testing
%mvn_package :opencensus-impl* opencensus-java-impl
%mvn_package :opencensus-* opencensus-java

# Compile against the current reactor's context. Restore Gradle's
# compile-only dependencies and the AutoValue processor.
%pom_change_dep :grpc-context io.grpc:grpc-context:%{grpc_version} opencensus/api
# Mockito 4 renamed the no-interactions assertion.
sed -i 's/verifyZeroInteractions/verifyNoInteractions/g' \
    opencensus/api/src/test/java/io/opencensus/trace/{CurrentSpanUtils,Tracer}Test.java
for part in api testing impl_core impl contrib/grpc_metrics contrib/http_util; do
    %pom_add_dep com.google.code.findbugs:jsr305:any:provided "opencensus/$part"
    %pom_add_dep com.google.errorprone:error_prone_annotations:any:provided "opencensus/$part"
    %pom_add_dep org.checkerframework:checker-qual:any:provided "opencensus/$part"
done
for part in api impl_core; do
    %pom_add_dep com.google.auto.value:auto-value-annotations:any:provided "opencensus/$part"
    %pom_add_dep com.google.auto.value:auto-value:any:provided "opencensus/$part"
    %pom_add_plugin :maven-compiler-plugin "opencensus/$part" '
      <configuration>
        <annotationProcessors>
          <annotationProcessor>com.google.auto.value.processor.AutoValueProcessor</annotationProcessor>
        </annotationProcessors>
      </configuration>'
done

# Promote the Gradle implementation dependencies to the compile class path.
# The full Java protobuf runtime also contains the lite API.
%pom_remove_dep com.google.android:annotations core
sed -i '/^import android.annotation.SuppressLint;/d; /@SuppressLint("all")/d' \
    core/src/main/java/io/grpc/internal/JndiResourceResolverFactory.java
%pom_change_dep :protobuf-javalite com.google.protobuf:protobuf-java protobuf-lite
%pom_add_dep io.opencensus:opencensus-api:%{census_version} testing
for part in api context core stub util inprocess protobuf-lite protobuf testing census; do
    %pom_xpath_set "pom:dependencies/pom:dependency/pom:scope[.='runtime']" compile "$part"
    case $part in
        api) module=io.grpc ;;
        core) module=io.grpc.internal ;;
        protobuf-lite) module=io.grpc.protobuf.lite ;;
        *) module=io.grpc.$part ;;
    esac
    %pom_add_plugin :maven-jar-plugin "$part" "
      <configuration>
        <archive>
          <manifestEntries>
            <Automatic-Module-Name>$module</Automatic-Module-Name>
            <Implementation-Title>grpc-$part</Implementation-Title>
            <Implementation-Version>%{grpc_version}</Implementation-Version>
          </manifestEntries>
        </archive>
      </configuration>"
done

# Core tests require the transports, Census interceptors and test helpers.
# Run the upstream source sets together after all providers are available.
mkdir -p tests/src/test/{java,resources}
for part in api core stub util inprocess protobuf-lite protobuf testing census testing-proto; do
    mv "$part"/src/test "$part"/src/grpc-tests
    cp -a "$part"/src/grpc-tests/java/. tests/src/test/java/
    if [ -d "$part"/src/grpc-tests/resources ]; then
        cp -a "$part"/src/grpc-tests/resources/. tests/src/test/resources/
    fi
    if [ -d "$part"/src/testFixtures/java ]; then
        cp -a "$part"/src/testFixtures/java/. tests/src/test/java/
    fi
done
cp -a testing-proto/src/generated/main/grpc/. tests/src/test/java/
protoc -I testing-proto/src/main/proto --java_out=tests/src/test/java \
    testing-proto/src/main/proto/io/grpc/testing/protobuf/simpleservice.proto
protoc -I protobuf-lite/src/grpc-tests/proto --java_out=lite:tests/src/test/java \
    protobuf-lite/src/grpc-tests/proto/simple_recursive.proto

cat > tests/pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.grpc</groupId>
  <artifactId>grpc-tests</artifactId>
  <version>%{grpc_version}</version>
</project>
POM
for part in api core stub util inprocess protobuf-lite protobuf testing census; do
    %pom_add_dep io.grpc:grpc-$part:%{grpc_version}:test tests
done
%pom_add_dep io.opencensus:opencensus-impl:%{census_version}:test tests
%pom_add_dep com.google.guava:guava-testlib:any:test tests
%pom_add_dep com.google.truth:truth:any:test tests
%pom_add_dep org.mockito:mockito-core:any:test tests
%pom_add_dep junit:junit:any:test tests
%pom_add_plugin :maven-surefire-plugin tests '
  <dependencies>
    <dependency>
      <groupId>org.apache.maven.surefire</groupId>
      <artifactId>surefire-junit4</artifactId>
      <version>SYSTEM</version>
    </dependency>
  </dependencies>'

%build -a
g++ %{build_cxxflags} -std=c++17 -DGRPC_VERSION=%{grpc_version} \
    compiler/src/java_plugin/cpp/*.cpp -lprotoc $(pkg-config --cflags --libs protobuf) \
    %{build_ldflags} -o protoc-gen-grpc-java

%install -a
install -Dpm 0755 protoc-gen-grpc-java %{buildroot}%{_bindir}/protoc-gen-grpc-java

%files libs -f .mfiles-grpc-java-libs
%doc README.md
%license LICENSE NOTICE.txt

%files compiler
%license LICENSE NOTICE.txt
%{_bindir}/protoc-gen-grpc-java

%files testing -f .mfiles-grpc-java-testing
%license LICENSE NOTICE.txt

%files census -f .mfiles-grpc-java-census
%license LICENSE NOTICE.txt

%files -n opencensus-java -f .mfiles-opencensus-java
%doc opencensus/README.md
%license opencensus/LICENSE

%files -n opencensus-java-impl -f .mfiles-opencensus-java-impl
%license opencensus/LICENSE

%files -n opencensus-java-testing -f .mfiles-opencensus-java-testing
%license opencensus/LICENSE

%changelog
%autochangelog
