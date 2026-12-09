# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           typesafe-config
Version:        1.4.5
Release:        %autorelease
Summary:        Typesafe configuration library for Java and Scala
License:        Apache-2.0
URL:            https://github.com/lightbend/config
VCS:            git:https://github.com/lightbend/config.git
#!RemoteAsset:  sha256:4e17ad7d6a83922a9f1f7b65a33a2d33052a85314303d6f6e318ca3caf9c5d75
Source0:        %{maven_central_mirror}/com/typesafe/config/%{version}/config-%{version}-sources.jar
#!RemoteAsset:  sha256:aac73b3148f6d1d7111dbca32099f68d26c644c6813ae1e4f05f6579aa2663fe
Source1:        https://raw.githubusercontent.com/lightbend/config/v%{version}/LICENSE-2.0.txt
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Typesafe Config is a configuration library for JVM languages. It is required
by Apache Pekko and Apache Flink.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE-2.0.txt
cat > config.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.typesafe</groupId><artifactId>config</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find com -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 11 -encoding UTF-8 -d target/classes @sources
jar --create --file target/config.jar -C target/classes .
%mvn_artifact config.pom target/config.jar
%install
%mvn_install
%check
jar tf target/config.jar | grep -Fx 'com/typesafe/config/ConfigFactory.class'
%files -f .mfiles
%license LICENSE-2.0.txt
%changelog
%autochangelog
