# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           py4j
Version:        0.10.9.9
Release:        %autorelease
Summary:        Bridge between Python and Java
License:        BSD-3-Clause
URL:            https://www.py4j.org/
VCS:            git:https://github.com/py4j/py4j.git
#!RemoteAsset:  sha256:651c899e7da5a48162820591470f86ceec91150b314ce740735717055cdf62f6
Source0:        %{maven_central_mirror}/net/sf/py4j/py4j/%{version}/py4j-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Py4J enables Python programs to dynamically access Java objects, and is required by PySpark.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > py4j.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>net.sf.py4j</groupId><artifactId>py4j</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find . -type f -name '*.java' -not -path './target/*' | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d target/classes @sources
jar --create --file target/py4j.jar -C target/classes .
%mvn_artifact py4j.pom target/py4j.jar
%install
%mvn_install
%check
jar tf target/py4j.jar | grep -Fx 'py4j/GatewayServer.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
