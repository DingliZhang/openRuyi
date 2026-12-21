# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           grpc-java-extensions
Version:        1.86.0
Release:        %autorelease
Summary:        Google Cloud transports and observability for Java gRPC
License:        Apache-2.0
URL:            https://github.com/grpc/grpc-java
VCS:            git:https://github.com/grpc/grpc-java.git
#!RemoteAsset:  sha256:6bf087bf5bb0dd616d66e8af34b400478d7e770688e0476fee2210d8fda4dc23
Source0:        https://codeload.github.com/grpc/grpc-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:78ecdd8d64829704074140530bf7bfe4d835fe096b2538ef8fec4da4da03cade
Source1:        https://maven.aliyun.com/repository/central/io/grpc/grpc-auth/%{version}/grpc-auth-%{version}.pom
#!RemoteAsset:  sha256:1eb0b4c1648ab988ebf573352d241b7896ed4cc3d18cdc5ccbcc9f205d855340
Source2:        https://maven.aliyun.com/repository/central/io/grpc/grpc-grpclb/%{version}/grpc-grpclb-%{version}.pom
#!RemoteAsset:  sha256:31d60e3621fcbb95d43a3ae769268915fc5b63d3e75b4de1d87cf5288430f6cc
Source3:        https://maven.aliyun.com/repository/central/io/grpc/grpc-alts/%{version}/grpc-alts-%{version}.pom
#!RemoteAsset:  sha256:d7aa5b2fe5707b1dc1603f50ca25f965ece7ea2cff874158546c7a3f3ffe5a96
Source4:        https://maven.aliyun.com/repository/central/io/grpc/grpc-rls/%{version}/grpc-rls-%{version}.pom
#!RemoteAsset:  sha256:8abb4e0abd1e262703d104c59f61d616f54a3d6c199db57a7f510e32a5057906
Source5:        https://maven.aliyun.com/repository/central/io/grpc/grpc-xds/%{version}/grpc-xds-%{version}.pom
#!RemoteAsset:  sha256:c7dba5a6ac4fdebe2060c2a5a8ef1ec4df9fe5de7d1369644a9d1c0847ca1194
Source6:        https://maven.aliyun.com/repository/central/io/grpc/grpc-googleapis/%{version}/grpc-googleapis-%{version}.pom
#!RemoteAsset:  sha256:b7ea2e70711207096086921c6087d407322b09581ffb151f9566104381d61878
Source7:        https://maven.aliyun.com/repository/central/io/grpc/grpc-opentelemetry/%{version}/grpc-opentelemetry-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.api.grpc:proto-google-common-protos)
BuildRequires:  mvn(com.google.auth:google-auth-library-credentials)
BuildRequires:  mvn(com.google.auth:google-auth-library-oauth2-http)
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util)
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(dev.cel:protobuf)
BuildRequires:  mvn(dev.cel:runtime)
BuildRequires:  grpc-java-compiler
BuildRequires:  mvn(io.grpc:grpc-api)
BuildRequires:  mvn(io.grpc:grpc-context)
BuildRequires:  mvn(io.grpc:grpc-core)
BuildRequires:  mvn(io.grpc:grpc-netty)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-services)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(io.grpc:grpc-util)
BuildRequires:  mvn(io.netty:netty-codec)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport-classes-epoll)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.conscrypt:conscrypt-openjdk)
BuildRequires:  protobuf-devel

%description
These modules provide authentication, ALTS, load balancing, route lookup,
xDS, Google API name resolution and OpenTelemetry support for gRPC Java.

%prep
%autosetup -n grpc-java-%{version}
# The core gRPC package supplies the compiler and transports before
# Google Auth and the OpenTelemetry exporters become available.
cp -p %{SOURCE1} auth/pom.xml
cp -p %{SOURCE2} grpclb/pom.xml
cp -p %{SOURCE3} alts/pom.xml
cp -p %{SOURCE4} rls/pom.xml
cp -p %{SOURCE5} xds/pom.xml
cp -p %{SOURCE6} googleapis/pom.xml
cp -p %{SOURCE7} opentelemetry/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.grpc</groupId>
  <artifactId>grpc-extensions-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>auth</module>
    <module>grpclb</module>
    <module>alts</module>
    <module>rls</module>
    <module>xds</module>
    <module>googleapis</module>
    <module>opentelemetry</module>
  </modules>
</project>
EOF
%mvn_package :grpc-extensions-reactor __noinstall
# Gradle publishes implementation dependencies with runtime scope.
%pom_xpath_set -r "pom:dependencies/pom:dependency/pom:scope[.='runtime']" compile
# Upstream mixes Android and JRE versions of Guava. All modules use
# the system Guava API already selected by the gRPC core libraries.
%pom_xpath_set -r "pom:dependency[pom:groupId='com.google.guava' and pom:artifactId='guava']/pom:version" any
%pom_change_dep :grpc-netty-shaded io.grpc:grpc-netty alts xds
%pom_change_dep :conscrypt-openjdk-uber org.conscrypt:conscrypt-openjdk alts
%pom_add_dep javax.annotation:javax.annotation-api:any:provided grpclb alts rls xds
%pom_add_dep io.netty:netty-transport-classes-epoll:any:provided xds
for part in rls xds opentelemetry; do
    %pom_add_dep com.google.auto.value:auto-value:any:provided "$part"
    %pom_add_plugin :maven-compiler-plugin "$part" '
      <configuration>
        <annotationProcessors>
          <annotationProcessor>com.google.auto.value.processor.AutoValueProcessor</annotationProcessor>
        </annotationProcessors>
      </configuration>'
done

# Match the upstream relocation of private xDS protocol classes while
# retaining the distribution Netty API shared with grpc-netty.
%pom_add_plugin :maven-shade-plugin xds '
  <executions>
    <execution>
      <phase>package</phase>
      <goals><goal>shade</goal></goals>
      <configuration>
        <createDependencyReducedPom>false</createDependencyReducedPom>
        <artifactSet><includes><include>io.grpc:grpc-xds</include><include>dev.cel:*</include></includes></artifactSet>
        <relocations>
          <relocation><pattern>com.github.udpa</pattern><shadedPattern>io.grpc.xds.shaded.com.github.udpa</shadedPattern></relocation>
          <relocation><pattern>com.github.xds</pattern><shadedPattern>io.grpc.xds.shaded.com.github.xds</shadedPattern></relocation>
          <relocation><pattern>com.google.api.expr</pattern><shadedPattern>io.grpc.xds.shaded.com.google.api.expr</shadedPattern></relocation>
          <relocation><pattern>com.google.security</pattern><shadedPattern>io.grpc.xds.shaded.com.google.security</shadedPattern></relocation>
          <relocation><pattern>dev.cel.expr</pattern><shadedPattern>io.grpc.xds.shaded.dev.cel.expr</shadedPattern></relocation>
          <relocation><pattern>envoy.annotations</pattern><shadedPattern>io.grpc.xds.shaded.envoy.annotations</shadedPattern></relocation>
          <relocation><pattern>io.envoyproxy</pattern><shadedPattern>io.grpc.xds.shaded.io.envoyproxy</shadedPattern></relocation>
          <relocation><pattern>udpa.annotations</pattern><shadedPattern>io.grpc.xds.shaded.udpa.annotations</shadedPattern></relocation>
          <relocation><pattern>xds.annotations</pattern><shadedPattern>io.grpc.xds.shaded.xds.annotations</shadedPattern></relocation>
        </relocations>
      </configuration>
    </execution>
  </executions>'

for part in auth grpclb alts rls xds googleapis opentelemetry; do
    %pom_add_plugin :maven-jar-plugin "$part" "
      <configuration>
        <archive>
          <manifestEntries>
            <Automatic-Module-Name>io.grpc.$part</Automatic-Module-Name>
            <Implementation-Title>grpc-$part</Implementation-Title>
            <Implementation-Version>%{version}</Implementation-Version>
          </manifestEntries>
        </archive>
      </configuration>"
done

%build -p
for part in grpclb alts rls; do
    dir="$part/src/main"
    protoc -I "$dir/proto" -I %{_includedir} \
        --java_out="$dir/java" --grpc-java_out="$dir/java" \
        $(find "$dir/proto" -name '*.proto' | sort)
done
cp -a xds/third_party/zero-allocation-hashing/main/java/. xds/src/main/java/
mkdir common-protos
(cd common-protos && jar -xf %{_javadir}/google-common-protos/proto-google-common-protos.jar google)
protoc -I %{_includedir} -I common-protos \
    -I xds/third_party/cel-spec/src/main/proto \
    -I xds/third_party/envoy/src/main/proto \
    -I xds/third_party/googleapis/src/main/proto \
    -I xds/third_party/protoc-gen-validate/src/main/proto \
    -I xds/third_party/xds/src/main/proto \
    --java_out=xds/src/main/java --grpc-java_out=xds/src/main/java \
    $(find xds/third_party ! -path '*/cel-spec/*' -path '*/src/main/proto/*.proto' | sort)
mkdir protocol-licenses
for project in xds/third_party/*; do
    cp -p "$project/LICENSE" "protocol-licenses/$(basename "$project")"
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE.txt protocol-licenses/

%changelog
%autochangelog
