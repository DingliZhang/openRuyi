# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           commons-dbcp2
Version:        2.9.0
Release:        %autorelease
Summary:        Apache Commons database connection pooling library
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-dbcp/
VCS:            git:https://gitbox.apache.org/repos/asf/commons-dbcp.git
#!RemoteAsset:  sha256:7de01cc3fa613725d4e7619c8c69b0baa3fe0a17fd6eb4ac93ae7e7006881cad
Source0:        %{maven_central_mirror}/org/apache/commons/commons-dbcp2/%{version}/commons-dbcp2-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.commons:commons-pool2)

%description
Apache Commons DBCP provides JDBC connection pooling. Optional managed
JTA integration is omitted from this bootstrap build.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE.txt LICENSE
cp -p META-INF/NOTICE.txt NOTICE
rm -rf org/apache/commons/dbcp2/managed
cat > commons-dbcp2.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.commons</groupId><artifactId>commons-dbcp2</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.apache.commons</groupId><artifactId>commons-pool2</artifactId><version>2.11.1</version></dependency><dependency><groupId>commons-logging</groupId><artifactId>commons-logging</artifactId><version>1.3.5</version></dependency></dependencies></project>
POM
%mvn_artifact commons-dbcp2.pom target/commons-dbcp2.jar

%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/sources
classpath="$(xmvn-resolve org.apache.commons:commons-pool2):$(xmvn-resolve commons-logging:commons-logging)"
javac --release 8 -encoding UTF-8 -cp "$classpath" -d target/classes @target/sources
jar --create --file target/commons-dbcp2.jar -C target/classes .

%install
%mvn_install

%check
jar tf target/commons-dbcp2.jar | grep -Fx 'org/apache/commons/dbcp2/BasicDataSource.class'
jar tf target/commons-dbcp2.jar | grep -Fx 'org/apache/commons/dbcp2/PoolingDataSource.class'

%files -f .mfiles
%license LICENSE
%doc NOTICE

%changelog
%autochangelog
