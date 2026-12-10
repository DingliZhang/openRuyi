# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global java_home %{_libdir}/jvm/java-25-openjdk

Name:           libfb303
Version:        0.9.3
Release:        %autorelease
Summary:        Java fb303 service definitions for Apache Hive
License:        Apache-2.0
URL:            https://github.com/apache/thrift
#!RemoteAsset:  sha256:f59701fcf2f4418763322ccc665cb145a6ba885b55a31c1308ab32703f029461
Source0:        https://raw.githubusercontent.com/apache/thrift/%{version}/contrib/fb303/java/src/FacebookBase.java
#!RemoteAsset:  sha256:925771d4a9a4288ec95926ccc3f7a8feab68368171ae9efe34bacf21703f8547
Source1:        https://raw.githubusercontent.com/apache/thrift/%{version}/contrib/fb303/if/fb303.thrift
Source2:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  thrift
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
BuildRequires:  mvn(javax.annotation:javax.annotation-api)

%description
Java service definitions generated from the Apache Thrift fb303 interface.
Hive's metastore Thrift service extends this legacy interface.

%prep
%autosetup -c -T
cp -p %{SOURCE0} FacebookBase.java
cp -p %{SOURCE1} fb303.thrift
cp -p %{SOURCE2} LICENSE.txt

%build
thrift -gen java fb303.thrift
cp -p FacebookBase.java gen-java/
install -d target/classes
find gen-java -name '*.java' | LC_ALL=C sort > target/sources
javac --release 11 -encoding UTF-8 \
    -cp %{_datadir}/java/libthrift.jar:%{_datadir}/java/slf4j-api.jar:%{_datadir}/java/javax.annotation-api.jar \
    -d target/classes @target/sources
jar --create --file target/libfb303.jar -C target/classes .
cat > libfb303.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.thrift</groupId><artifactId>libfb303</artifactId><version>0.9.3</version><packaging>jar</packaging><dependencies><dependency><groupId>org.apache.thrift</groupId><artifactId>libthrift</artifactId><version>0.22.0</version></dependency></dependencies></project>
POM
%mvn_artifact libfb303.pom target/libfb303.jar

%install
%mvn_install

%check
jar tf target/libfb303.jar | grep -Fx 'com/facebook/fb303/FacebookService.class'
jar tf target/libfb303.jar | grep -Fx 'com/facebook/fb303/FacebookBase.class'

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
