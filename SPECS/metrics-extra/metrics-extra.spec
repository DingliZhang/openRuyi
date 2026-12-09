# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           metrics-extra
Version:        4.2.37
Release:        %autorelease
Summary:        Dropwizard Metrics integration modules
License:        Apache-2.0
URL:            https://metrics.dropwizard.io/
VCS:            git:https://github.com/dropwizard/metrics.git
#!RemoteAsset:  sha256:49d4e5102506f83b9cbe27bd09c3e8b128bacc8fa4d58e5f139ef7ae589b74fb
Source0:        %{maven_central_mirror}/io/dropwizard/metrics/metrics-jvm/%{version}/metrics-jvm-%{version}-sources.jar
#!RemoteAsset:  sha256:ec74b272a3b40a53a66d98992ede5a81f10b0ae4db4262dcf534188d88256f87
Source1:        %{maven_central_mirror}/io/dropwizard/metrics/metrics-json/%{version}/metrics-json-%{version}-sources.jar
#!RemoteAsset:  sha256:3e6cad8ca603cf6f5c6fae18ec0cafa2136ec85a970396da7a9db05a0750131f
Source2:        %{maven_central_mirror}/io/dropwizard/metrics/metrics-graphite/%{version}/metrics-graphite-%{version}-sources.jar
#!RemoteAsset:  sha256:8207ede5df96305e0146a1492c5e2f7d93856f9cfff02200d39fbac61494a4b3
Source3:        %{maven_central_mirror}/io/dropwizard/metrics/metrics-jmx/%{version}/metrics-jmx-%{version}-sources.jar
Source4:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core) = %{version}
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind) = 2.14.3
%description
Dropwizard Metrics JVM, JSON, Graphite, and JMX integration modules. The
RabbitMQ Graphite sender is omitted to avoid the RabbitMQ client dependency.
%prep
%autosetup -c -T
for pair in 'jvm %{SOURCE0}' 'json %{SOURCE1}' 'graphite %{SOURCE2}' 'jmx %{SOURCE3}';do set -- $pair;install -d "$1-src";(cd "$1-src" && unzip -q "$2");done
cp -p %{SOURCE4} LICENSE
rm -f graphite-src/com/codahale/metrics/graphite/GraphiteRabbitMQ.java
rm -f json-src/com/codahale/metrics/json/HealthCheckModule.java
make_pom(){ cat > "metrics-$1.pom" <<POM
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>io.dropwizard.metrics</groupId><artifactId>metrics-$1</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies>$2</dependencies></project>
POM
}
core='<dependency><groupId>io.dropwizard.metrics</groupId><artifactId>metrics-core</artifactId><version>%{version}</version></dependency>'
slf='<dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency>'
jackson='<dependency><groupId>com.fasterxml.jackson.core</groupId><artifactId>jackson-databind</artifactId><version>2.14.3</version></dependency>'
make_pom jvm "$core$slf"
make_pom json "$core$jackson"
make_pom graphite "$core$slf"
make_pom jmx "$core$slf"
%build
core=$(xmvn-resolve io.dropwizard.metrics:metrics-core:%{version})
slf4j=$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)
jackson_databind=$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind:2.14.3)
jackson_core=$(xmvn-resolve com.fasterxml.jackson.core:jackson-core:2.14.3)
jackson_annotations=$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations:2.14.3)
compile_one(){ module=$1;shift;install -d "target/$module-classes";find "$module-src" -name '*.java'|LC_ALL=C sort > "target/$module-sources";javac --release 8 -encoding UTF-8 -cp "$*" -d "target/$module-classes" @"target/$module-sources";jar --create --file "target/metrics-$module.jar" -C "target/$module-classes" .;}
compile_one jvm "$core:$slf4j"
compile_one json "$core:$jackson_databind:$jackson_core:$jackson_annotations"
compile_one graphite "$core:$slf4j"
compile_one jmx "$core:$slf4j"
%mvn_artifact metrics-jvm.pom target/metrics-jvm.jar
%mvn_artifact metrics-json.pom target/metrics-json.jar
%mvn_artifact metrics-graphite.pom target/metrics-graphite.jar
%mvn_artifact metrics-jmx.pom target/metrics-jmx.jar
%install
%mvn_install
%check
jar tf target/metrics-jvm.jar | grep -Fx 'com/codahale/metrics/jvm/JvmAttributeGaugeSet.class'
jar tf target/metrics-json.jar | grep -Fx 'com/codahale/metrics/json/MetricsModule.class'
jar tf target/metrics-jmx.jar | grep -Fx 'com/codahale/metrics/jmx/JmxReporter.class'
! jar tf target/metrics-graphite.jar | grep RabbitMQ
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
