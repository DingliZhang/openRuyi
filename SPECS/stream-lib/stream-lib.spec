# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           stream-lib
Version:        2.9.8
Release:        %autorelease
Summary:        Stream summary and cardinality algorithms for Java
License:        Apache-2.0
URL:            https://github.com/addthis/stream-lib
VCS:            git:https://github.com/addthis/stream-lib.git
#!RemoteAsset:  sha256:73483f3e3e376de73dfaa36fe4cd907d3f1b01f1c72aeb6800413bea4ba28130
Source0:        %{maven_central_mirror}/com/clearspring/analytics/stream/%{version}/stream-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Stream summary, cardinality, frequency, and membership algorithms. The
fastutil-backed QDigest implementation is omitted; Apache Spark uses the
HyperLogLogPlus implementation, which has no fastutil dependency.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
rm -f com/clearspring/analytics/stream/quantile/QDigest.java
cat > stream.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.clearspring.analytics</groupId><artifactId>stream</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find com -name '*.java' | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d target/classes @sources
jar --create --file target/stream.jar -C target/classes .
%mvn_artifact stream.pom target/stream.jar
%install
%mvn_install
%check
jar tf target/stream.jar | grep -Fx 'com/clearspring/analytics/stream/cardinality/HyperLogLogPlus.class'
! jar tf target/stream.jar | grep -Fx 'com/clearspring/analytics/stream/quantile/QDigest.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
