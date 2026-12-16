# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           grpc-java-extensions
Version:        1.76.0
Release:        %autorelease
Summary:        Google Cloud transports and observability for Java gRPC
License:        Apache-2.0
URL:            https://github.com/grpc/grpc-java
VCS:            git:https://github.com/grpc/grpc-java.git
#!RemoteAsset:  sha256:8c7ec45c35b0956044041799f7a028ccf76eb6c1fc8bde7bb3fcd8d896eb7b70
Source0:        https://codeload.github.com/grpc/grpc-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:5b08a0d47ca0d826aa525a1bc5a30223a91e5e523cb82ab4c8dc2d9bf7673c37
Source1:        https://maven.aliyun.com/repository/central/io/grpc/grpc-auth/%{version}/grpc-auth-%{version}.pom
#!RemoteAsset:  sha256:762c4d1394c83ac042c12c88347d697288dcf508fb1faadb46ecb3ccacad7c8e
Source2:        https://maven.aliyun.com/repository/central/io/grpc/grpc-grpclb/%{version}/grpc-grpclb-%{version}.pom
#!RemoteAsset:  sha256:d7e5a9f05927f10edf17c172dc67633a8871ddc897bd346c81dc02fa88696d7f
Source3:        https://maven.aliyun.com/repository/central/io/grpc/grpc-alts/%{version}/grpc-alts-%{version}.pom
#!RemoteAsset:  sha256:cba13e25df27dbbc37f37530864b626719ff40e047bfc5156f198b7d71fea8d7
Source4:        https://maven.aliyun.com/repository/central/io/grpc/grpc-rls/%{version}/grpc-rls-%{version}.pom
#!RemoteAsset:  sha256:e6d1ca25ed0aaafe2c88cc9be358368c4d4c759f3b810c01e90df0e75bd97c50
Source5:        https://maven.aliyun.com/repository/central/io/grpc/grpc-xds/%{version}/grpc-xds-%{version}.pom
#!RemoteAsset:  sha256:79e8650e04eb36d67669a19131c1dce79020a6d146082b6eea43ce631777c4d3
Source6:        https://maven.aliyun.com/repository/central/io/grpc/grpc-googleapis/%{version}/grpc-googleapis-%{version}.pom
#!RemoteAsset:  sha256:9fe080e347f57cb536e24f956b800395cb317efd71f12b371df15e33b071d455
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
        <artifactSet><includes><include>io.grpc:grpc-xds</include></includes></artifactSet>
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
    $(find xds/third_party -path '*/src/main/proto/*.proto' | sort)
mkdir protocol-licenses
for project in xds/third_party/*; do
    cp -p "$project/LICENSE" "protocol-licenses/$(basename "$project")"
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE.txt protocol-licenses/

%changelog
%autochangelog
