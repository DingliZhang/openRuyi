# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           apache-curator
Version:        5.4.0
Release:        %autorelease
Summary:        Apache Curator ZooKeeper client framework
License:        Apache-2.0
URL:            https://curator.apache.org/
VCS:            git:https://github.com/apache/curator.git
#!RemoteAsset:  sha256:756d5aed37dda4444dea2cc10c52b5c35d06605725c7cd5d9839b8b9675fa107
Source0:        %{maven_central_mirror}/org/apache/curator/curator-client/%{version}/curator-client-%{version}-sources.jar
#!RemoteAsset:  sha256:f305aaf7a76832d003543b579a61bf9fe80c928def7200f6bc534a76030f5ce4
Source1:        %{maven_central_mirror}/org/apache/curator/curator-framework/%{version}/curator-framework-%{version}-sources.jar
#!RemoteAsset:  sha256:3bc665b4d40641217993b1e37057cbaa0fd1c93e732278657751a10af6d771ee
Source2:        %{maven_central_mirror}/org/apache/curator/curator-recipes/%{version}/curator-recipes-%{version}-sources.jar
Source3:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.guava:failureaccess:1.0.3) = 1.0.3
BuildRequires:  mvn(com.google.guava:guava:33.4.8-jre)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper) = 3.8.6
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
%description
Apache Curator is a Java client framework for Apache ZooKeeper. This package
contains curator-client, curator-framework, and curator-recipes.
%prep
%autosetup -c -T
mkdir curator-client curator-framework curator-recipes
(cd curator-client && unzip -q %{SOURCE0})
(cd curator-framework && unzip -q %{SOURCE1})
(cd curator-recipes && unzip -q %{SOURCE2})
cp -p %{SOURCE3} LICENSE
python3 - <<'POMS'
modules = {
    'curator-client': '<dependency><groupId>org.apache.zookeeper</groupId><artifactId>zookeeper</artifactId><version>3.8.6</version></dependency><dependency><groupId>com.google.guava</groupId><artifactId>guava</artifactId><version>33.4.8-jre</version></dependency><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency>',
    'curator-framework': '<dependency><groupId>org.apache.curator</groupId><artifactId>curator-client</artifactId><version>%{version}</version></dependency>',
    'curator-recipes': '<dependency><groupId>org.apache.curator</groupId><artifactId>curator-framework</artifactId><version>%{version}</version></dependency>',
}
for artifact, dependencies in modules.items():
    with open(artifact + '.pom', 'w') as stream:
        stream.write('<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.curator</groupId>')
        stream.write('<artifactId>' + artifact + '</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies>')
        stream.write(dependencies + '</dependencies></project>\n')
POMS
%build
zk=$(xmvn-resolve org.apache.zookeeper:zookeeper:3.8.6)
jute=$(xmvn-resolve org.apache.zookeeper:zookeeper-jute:3.8.6)
guava=$(xmvn-resolve com.google.guava:guava:33.4.8-jre)
failureaccess=$(xmvn-resolve com.google.guava:failureaccess)
slf4j=$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)
jackson_core=$(xmvn-resolve com.fasterxml.jackson.core:jackson-core)
jackson_databind=$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind)
jackson_annotations=$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations)
base_cp="$zk:$jute:$guava:$failureaccess:$slf4j:$jackson_core:$jackson_databind:$jackson_annotations"
compile_module() {
    module="$1"
    extra="$2"
    install -d "target/$module-classes"
    find "$module" -type f -name '*.java' -print | LC_ALL=C sort > "target/$module-sources"
    javac --release 11 -encoding UTF-8 -cp "$base_cp$extra" -d "target/$module-classes" @"target/$module-sources"
    jar --create --file "target/$module.jar" -C "target/$module-classes" .
}
compile_module curator-client ''
compile_module curator-framework ":$PWD/target/curator-client.jar"
compile_module curator-recipes ":$PWD/target/curator-client.jar:$PWD/target/curator-framework.jar"
%mvn_artifact curator-client.pom target/curator-client.jar
%mvn_artifact curator-framework.pom target/curator-framework.jar
%mvn_artifact curator-recipes.pom target/curator-recipes.jar
%install
%mvn_install
%check
jar tf target/curator-client.jar | grep -Fx 'org/apache/curator/CuratorZookeeperClient.class'
jar tf target/curator-framework.jar | grep -Fx 'org/apache/curator/framework/CuratorFramework.class'
jar tf target/curator-recipes.jar | grep -Fx 'org/apache/curator/framework/recipes/leader/LeaderLatch.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
