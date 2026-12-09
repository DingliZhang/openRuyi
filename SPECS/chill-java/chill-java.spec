# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           chill-java
Version:        0.10.0
Release:        %autorelease
Summary:        Java Kryo serialization helpers from Twitter Chill
License:        Apache-2.0
URL:            https://github.com/twitter/chill
VCS:            git:https://github.com/twitter/chill.git
#!RemoteAsset:  sha256:e55d2e3c99f05ea28cd33b0018a7a937cda0783109b15cfdf614cd0c545d0cb7
Source0:        %{maven_central_mirror}/com/twitter/chill-java/%{version}/chill-java-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.esotericsoftware:kryo-shaded) = 4.0.3
BuildRequires:  mvn(org.objenesis:objenesis) = 3.4
%description
Chill-java provides Kryo serializers and helpers used by Apache Spark and
other Scala data-processing systems.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > chill-java.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.twitter</groupId><artifactId>chill-java</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>com.esotericsoftware</groupId><artifactId>kryo-shaded</artifactId><version>4.0.3</version></dependency><dependency><groupId>org.objenesis</groupId><artifactId>objenesis</artifactId><version>3.4</version></dependency></dependencies></project>
POM
%build
install -d target/classes
find com -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -cp /usr/share/java/kryo-shaded/kryo-shaded.jar:/usr/share/java/objenesis/objenesis.jar -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/chill-java.jar -C target/classes .
%mvn_artifact chill-java.pom target/chill-java.jar
%install
%mvn_install
%check
jar tf target/chill-java.jar | grep -Fx 'com/twitter/chill/java/Package.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
