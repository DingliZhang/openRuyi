# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global census_version 0.31.1

Name:           grpc-java
Version:        1.86.0
Release:        %autorelease
Summary:        Java libraries and protocol compiler plugin for gRPC
License:        Apache-2.0
URL:            https://grpc.io/
VCS:            git:https://github.com/grpc/grpc-java.git
#!RemoteAsset:  sha256:6bf087bf5bb0dd616d66e8af34b400478d7e770688e0476fee2210d8fda4dc23
Source0:        https://codeload.github.com/grpc/grpc-java/tar.gz/refs/tags/v%{version}#/grpc-java-v%{version}.tar.gz
# OpenCensus uses grpc-context and the gRPC Census interceptors use OpenCensus.
#!RemoteAsset:  sha256:d49942222b452ae295291ae95a084240045b8c84222c8a0ee68800ae15a1e9a3
Source1:        https://codeload.github.com/census-instrumentation/opencensus-java/tar.gz/refs/tags/v%{census_version}#/opencensus-java-v%{census_version}.tar.gz
#!RemoteAsset:  sha256:151e4ab732783e17bf61614430d198164944734a841ecaa1838e408387e4200c
Source2:        https://maven.aliyun.com/repository/central/io/grpc/grpc-api/%{version}/grpc-api-%{version}.pom
#!RemoteAsset:  sha256:5955d13c2e64457159735c3380ba8f579bc49e2110a392c0088248e1764f6d9b
Source3:        https://maven.aliyun.com/repository/central/io/grpc/grpc-context/%{version}/grpc-context-%{version}.pom
#!RemoteAsset:  sha256:38e4bc59f4aa4b0a1f7197d3c9abe4a98c9932589e902f2e5e0023ce64fdd739
Source4:        https://maven.aliyun.com/repository/central/io/grpc/grpc-core/%{version}/grpc-core-%{version}.pom
#!RemoteAsset:  sha256:2181a75f2119b22d9c507f5dfd16dfc3b0123cc67612bbfcf5be0ad1069bd864
Source5:        https://maven.aliyun.com/repository/central/io/grpc/grpc-stub/%{version}/grpc-stub-%{version}.pom
#!RemoteAsset:  sha256:5ea1593390a80f52104463b9094c4ca30f55986f0d90af4694aa8d44ce985061
Source6:        https://maven.aliyun.com/repository/central/io/grpc/grpc-util/%{version}/grpc-util-%{version}.pom
#!RemoteAsset:  sha256:96af0ba10a1587db5084a94abc0beada901afc574a21fb90d8c736a817796595
Source7:        https://maven.aliyun.com/repository/central/io/grpc/grpc-inprocess/%{version}/grpc-inprocess-%{version}.pom
#!RemoteAsset:  sha256:3ecf8ae55165e340cb5e91028c57b6cf42c74e40f0f6a305dcdbdc23c25e046d
Source8:        https://maven.aliyun.com/repository/central/io/grpc/grpc-protobuf-lite/%{version}/grpc-protobuf-lite-%{version}.pom
#!RemoteAsset:  sha256:3f387d6ecac292b388d1700477c666fee8c833fc7c504608eba90a87cce65aa2
Source9:        https://maven.aliyun.com/repository/central/io/grpc/grpc-protobuf/%{version}/grpc-protobuf-%{version}.pom
#!RemoteAsset:  sha256:0112558c43ad5951197425581156a1062ba2d676148213c7a7f939807bdeb39a
Source10:       https://maven.aliyun.com/repository/central/io/grpc/grpc-netty/%{version}/grpc-netty-%{version}.pom
#!RemoteAsset:  sha256:4c34d0b8eac3214bc186ffbd121e24f5f95eaedddfd63fc98bf6f70accfd4efc
Source11:       https://maven.aliyun.com/repository/central/io/grpc/grpc-census/%{version}/grpc-census-%{version}.pom
#!RemoteAsset:  sha256:b7f0fe3913308eb6b7e6221426a4ea07f4c4b9b8b4d55c2f61d9b80b4f6c1cc4
Source12:       https://maven.aliyun.com/repository/central/io/grpc/grpc-bom/%{version}/grpc-bom-%{version}.pom
#!RemoteAsset:  sha256:556f427e12090efb36a6087f7410abfe45de10107292d96fa63e4175174ecb76
Source13:       https://maven.aliyun.com/repository/central/io/opencensus/opencensus-api/%{census_version}/opencensus-api-%{census_version}.pom
#!RemoteAsset:  sha256:71ff8815a74fa5384349b09171950d21228ff95e76fc83bd18844684e3a117bb
Source14:       https://maven.aliyun.com/repository/central/io/opencensus/opencensus-contrib-grpc-metrics/%{census_version}/opencensus-contrib-grpc-metrics-%{census_version}.pom
#!RemoteAsset:  sha256:a834d1c826ac35d097826ad809f4159a697be5e3a1d3a88672a136f36cf6f4c4
Source15:       https://maven.aliyun.com/repository/central/io/grpc/grpc-services/%{version}/grpc-services-%{version}.pom
#!RemoteAsset:  sha256:7a9ee7e6231f98a1a745d11b4a23427e080fd796075c7c2bd96a78c819ef05e1
Source16:       https://maven.aliyun.com/repository/central/io/opencensus/opencensus-impl-core/%{census_version}/opencensus-impl-core-%{census_version}.pom
#!RemoteAsset:  sha256:e9c63123840846d18951d3650e9672f1043a4a6f5ad597c50dfca6d794c27aca
Source17:       https://maven.aliyun.com/repository/central/io/opencensus/opencensus-impl/%{census_version}/opencensus-impl-%{census_version}.pom
#!RemoteAsset:  sha256:ebe22c422217d662c7cee99476f0b52c80577ed445786ac299251befaa4c075b
Source18:       https://maven.aliyun.com/repository/central/io/opencensus/opencensus-contrib-http-util/%{census_version}/opencensus-contrib-http-util-%{census_version}.pom
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  gcc-c++
BuildRequires:  java-devel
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
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util)
BuildRequires:  mvn(com.lmax:disruptor)
BuildRequires:  mvn(io.netty:netty-codec-http2)
BuildRequires:  mvn(io.netty:netty-handler-proxy)
BuildRequires:  mvn(io.netty:netty-transport-native-unix-common)
BuildRequires:  mvn(io.perfmark:perfmark-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.codehaus.mojo:animal-sniffer-annotations)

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

%package netty
Summary:        Netty transport for Java gRPC
BuildArch:      noarch

%description netty
Client and server HTTP/2 transport for Java gRPC using the system Netty
libraries.

%package services
Summary:        Standard services for Java gRPC
BuildArch:      noarch

%description services
gRPC health checking, server reflection, channel diagnostics and binary
logging.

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
cp -p %{SOURCE10} netty/pom.xml
cp -p %{SOURCE11} census/pom.xml
cp -p %{SOURCE12} bom/pom.xml
cp -p %{SOURCE13} opencensus/api/pom.xml
cp -p %{SOURCE14} opencensus/contrib/grpc_metrics/pom.xml
cp -p %{SOURCE15} services/pom.xml
cp -p %{SOURCE16} opencensus/impl_core/pom.xml
cp -p %{SOURCE17} opencensus/impl/pom.xml
cp -p %{SOURCE18} opencensus/contrib/http_util/pom.xml
cp -a api/src/context/java/. api/src/main/java/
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
    <module>netty</module>
    <module>services</module>
    <module>census</module>
  </modules>
</project>
POM
%mvn_package :grpc-reactor __noinstall
%mvn_package :grpc-netty grpc-java-netty
%mvn_package :grpc-services grpc-java-services
%mvn_package :grpc-census grpc-java-census
%mvn_package :grpc-* grpc-java-libs
%mvn_package :opencensus-impl* opencensus-java-impl
%mvn_package :opencensus-* opencensus-java

# Compile against the current reactor's context. Restore Gradle's
# compile-only dependencies and the AutoValue processor.
%pom_change_dep :grpc-context io.grpc:grpc-context:%{grpc_version} opencensus/api
for part in api impl_core impl contrib/grpc_metrics contrib/http_util; do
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
%pom_add_dep javax.annotation:javax.annotation-api:any:provided services
for part in api context core stub util inprocess protobuf-lite protobuf netty services census; do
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

%build -p
g++ %{build_cxxflags} -std=c++17 -DGRPC_VERSION=%{grpc_version} \
    compiler/src/java_plugin/cpp/*.cpp -lprotoc $(pkg-config --cflags --libs protobuf) \
    %{build_ldflags} -o protoc-gen-grpc-java

# Generate service bindings with the plugin built from this release.
protoc -I services/src/main/proto -I %{_includedir} \
    --java_out=services/src/main/java \
    --plugin=protoc-gen-grpc-java="$PWD/protoc-gen-grpc-java" \
    --grpc-java_out=@generated=javax:services/src/main/java \
    $(find services/src/main/proto -name '*.proto' | sort)

%install -a
install -Dpm 0755 protoc-gen-grpc-java %{buildroot}%{_bindir}/protoc-gen-grpc-java

%files libs -f .mfiles-grpc-java-libs
%doc README.md
%license LICENSE NOTICE.txt

%files compiler
%license LICENSE NOTICE.txt
%{_bindir}/protoc-gen-grpc-java

%files netty -f .mfiles-grpc-java-netty
%license LICENSE NOTICE.txt

%files services -f .mfiles-grpc-java-services
%license LICENSE NOTICE.txt

%files census -f .mfiles-grpc-java-census
%license LICENSE NOTICE.txt

%files -n opencensus-java -f .mfiles-opencensus-java
%doc opencensus/README.md
%license opencensus/LICENSE

%files -n opencensus-java-impl -f .mfiles-opencensus-java-impl
%license opencensus/LICENSE

%changelog
%autochangelog
