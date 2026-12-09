# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           lmax-disruptor
Version:        3.4.4
Release:        %autorelease
Summary:        LMAX Disruptor concurrent programming framework
License:        Apache-2.0
URL:            https://lmax-exchange.github.io/disruptor/
VCS:            git:https://github.com/LMAX-Exchange/disruptor.git
#!RemoteAsset:  sha256:f1b0079fc8c8dcfc84f6c33259a0f09316f2901e7efb3eb601f6355058d3523c
Source0:        %{maven_central_mirror}/com/lmax/disruptor/%{version}/disruptor-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
High-performance inter-thread messaging library used by asynchronous logging
and event processing applications.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > disruptor.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.lmax</groupId>
  <artifactId>disruptor</artifactId>
  <version>%{version}</version>
  <packaging>jar</packaging>
</project>
POM

%build
install -d target/classes
find com -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > sources
javac -source 8 -target 8 -encoding UTF-8 -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/disruptor.jar -C target/classes .
%mvn_artifact disruptor.pom target/disruptor.jar

%install
%mvn_install

%check
jar tf target/disruptor.jar | grep -Fx 'com/lmax/disruptor/RingBuffer.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
