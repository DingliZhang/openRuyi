# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           dropwizard-metrics-hadoop-metrics2-reporter
Version:        0.1.2
Release:        %autorelease
Summary:        Dropwizard Metrics reporter for the Hadoop Metrics2 system
License:        Apache-2.0
URL:            https://github.com/joshelser/dropwizard-hadoop-metrics2
VCS:            git:https://github.com/joshelser/dropwizard-hadoop-metrics2.git
#!RemoteAsset:  sha256:0980d9e38fd53c7e24b44d4120389fc8db6f24b1c6f76bdf09cc9351e24209ad
Source0:        %{maven_central_mirror}/com/github/joshelser/dropwizard-metrics-hadoop-metrics2-reporter/%{version}/dropwizard-metrics-hadoop-metrics2-reporter-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
A small adapter that reports Dropwizard Metrics measurements through the
Hadoop Metrics2 system used by Hive metastore.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE
cp -p META-INF/NOTICE NOTICE
cat > reporter.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.github.joshelser</groupId><artifactId>dropwizard-metrics-hadoop-metrics2-reporter</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%mvn_artifact reporter.pom target/reporter.jar

%build
install -d target/classes
find com -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/sources
classpath="$(xmvn-resolve io.dropwizard.metrics:metrics-core):$(xmvn-resolve org.apache.hadoop:hadoop-common):$(xmvn-resolve org.slf4j:slf4j-api)"
javac --release 8 -encoding UTF-8 -cp "$classpath" -d target/classes @target/sources
jar --create --file target/reporter.jar -C target/classes .

%install
%mvn_install

%check
jar tf target/reporter.jar | grep -Fx 'com/github/joshelser/dropwizard/metrics/hadoop/HadoopMetrics2Reporter.class'

%files -f .mfiles
%license LICENSE
%doc NOTICE

%changelog
%autochangelog
