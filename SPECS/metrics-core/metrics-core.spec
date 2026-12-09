# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           metrics-core
Version:        4.2.37
Release:        %autorelease
Summary:        Dropwizard Metrics core library
License:        Apache-2.0
URL:            https://metrics.dropwizard.io/
VCS:            git:https://github.com/dropwizard/metrics.git
#!RemoteAsset:  sha256:46aa16c84f91d7309839710c53a30ff37684a92c518f02e18fe7d23c9739f828
Source0:        %{maven_central_mirror}/io/dropwizard/metrics/metrics-core/%{version}/metrics-core-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
%description
Dropwizard Metrics provides counters, gauges, histograms, meters, and timers
used by distributed data-processing systems.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > metrics-core.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>io.dropwizard.metrics</groupId><artifactId>metrics-core</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency></dependencies></project>
POM
%build
install -d target/classes
find com -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -cp /usr/share/java/slf4j2/slf4j-api.jar -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/metrics-core.jar -C target/classes .
%mvn_artifact metrics-core.pom target/metrics-core.jar
%install
%mvn_install
%check
jar tf target/metrics-core.jar | grep -Fx 'com/codahale/metrics/MetricRegistry.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
