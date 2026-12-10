# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           libthrift
Version:        0.23.0
Release:        %autorelease
Summary:        Apache Thrift Java runtime
License:        Apache-2.0
URL:            https://thrift.apache.org/
VCS:            git:https://github.com/apache/thrift.git
#!RemoteAsset:  sha256:10e8ccd8273313b8d212d272274529ad5196d19568a08d21dc16f8159294a49d
Source0:        %{maven_central_mirror}/org/apache/thrift/libthrift/%{version}/libthrift-%{version}-sources.jar
Source1:        LICENSE
Patch0:         HBASE-30194-01-servlet-javax.patch
Patch1:         HBASE-30194-02-httpclient4.patch
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
BuildRequires:  mvn(javax.servlet:javax.servlet-api) = 4.0.1
BuildRequires:  mvn(org.apache.httpcomponents:httpclient) = 4.5.14
BuildRequires:  mvn(org.apache.httpcomponents:httpcore) = 4.4.16
%description
Apache Thrift Java runtime. The optional HTTP client and servlet transports
use the javax.servlet and Apache HttpClient 4 surface required by HBase and
Hive. The HBase upstream compatibility patches are applied to the current
Thrift sources.
%prep
%autosetup -c -T -N
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
install -d src/main/java
mv org src/main/java/
patch -p1 < %{PATCH0}
patch -p1 < %{PATCH1}
cat > libthrift.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.thrift</groupId><artifactId>libthrift</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency><dependency><groupId>org.apache.commons</groupId><artifactId>commons-lang3</artifactId><version>3.17.0</version></dependency><dependency><groupId>javax.servlet</groupId><artifactId>javax.servlet-api</artifactId><version>4.0.1</version></dependency><dependency><groupId>org.apache.httpcomponents</groupId><artifactId>httpclient</artifactId><version>4.5.14</version></dependency><dependency><groupId>org.apache.httpcomponents</groupId><artifactId>httpcore</artifactId><version>4.4.16</version></dependency></dependencies></project>
POM
%build
install -d target/classes
find src/main/java/org -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > sources
slf4j=$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)
lang3=$(xmvn-resolve org.apache.commons:commons-lang3)
servlet=$(xmvn-resolve javax.servlet:javax.servlet-api:4.0.1)
httpclient=$(xmvn-resolve org.apache.httpcomponents:httpclient:4.5.14)
httpcore=$(xmvn-resolve org.apache.httpcomponents:httpcore:4.4.16)
javac --release 11 -encoding UTF-8 -cp "$slf4j:$lang3:$servlet:$httpclient:$httpcore" -d target/classes @sources
jar --create --file target/libthrift.jar -C target/classes .
%mvn_artifact libthrift.pom target/libthrift.jar
%install
%mvn_install
%check
jar tf target/libthrift.jar | grep -Fx 'org/apache/thrift/TBase.class'
jar tf target/libthrift.jar | grep -Fx 'org/apache/thrift/server/TSimpleServer.class'
jar tf target/libthrift.jar | grep -Fx 'org/apache/thrift/transport/THttpClient.class'
jar tf target/libthrift.jar | grep -Fx 'org/apache/thrift/server/TServlet.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
