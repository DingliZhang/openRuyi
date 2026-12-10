# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           libthrift
Version:        0.22.0
Release:        %autorelease
Summary:        Apache Thrift Java runtime
License:        Apache-2.0
URL:            https://thrift.apache.org/
VCS:            git:https://github.com/apache/thrift.git
#!RemoteAsset:  sha256:8496afccf06b06b57c3809983675e7aacf089b908eba1bcec52af65efd073478
Source0:        %{maven_central_mirror}/org/apache/thrift/libthrift/%{version}/libthrift-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
%description
Apache Thrift Java runtime. The optional HTTP client and servlet transports
are omitted from this bootstrap build because they require the Jakarta Servlet
and Apache HttpComponents 5 closures; the binary Thrift transports used by
HiveServer2 are retained.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
rm -f org/apache/thrift/THttpClientResponseHandler.java \
    org/apache/thrift/server/TExtensibleServlet.java \
    org/apache/thrift/server/TServlet.java \
    org/apache/thrift/transport/THttpClient.java
cat > libthrift.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.thrift</groupId><artifactId>libthrift</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency><dependency><groupId>org.apache.commons</groupId><artifactId>commons-lang3</artifactId><version>3.17.0</version></dependency></dependencies></project>
POM
%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > sources
slf4j=$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)
lang3=$(xmvn-resolve org.apache.commons:commons-lang3)
javac --release 11 -encoding UTF-8 -cp "$slf4j:$lang3" -d target/classes @sources
jar --create --file target/libthrift.jar -C target/classes .
%mvn_artifact libthrift.pom target/libthrift.jar
%install
%mvn_install
%check
jar tf target/libthrift.jar | grep -Fx 'org/apache/thrift/TBase.class'
jar tf target/libthrift.jar | grep -Fx 'org/apache/thrift/server/TSimpleServer.class'
! jar tf target/libthrift.jar | grep -Fx 'org/apache/thrift/transport/THttpClient.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
