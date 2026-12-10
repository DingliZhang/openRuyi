# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           protobuf4-java
Version:        4.34.0
Release:        %autorelease
Summary:        Protocol Buffers Java runtime
License:        BSD-3-Clause
URL:            https://protobuf.dev/
VCS:            git:https://github.com/protocolbuffers/protobuf.git
#!RemoteAsset:  sha256:1fc4150a3a503ce384b942e589a2d23710d5001d2573ca27e1a84408397c19b2
Source0:        %{maven_central_mirror}/com/google/protobuf/protobuf-java/%{version}/protobuf-java-%{version}-sources.jar
#!RemoteAsset:  sha256:61c47fabb1190e0acb2d47e67f31baac05d9b4ce69d7d1b43f6c83744f83898e
Source1:        https://codeload.github.com/protocolbuffers/protobuf/tar.gz/refs/tags/v34.0#/protobuf-34.0.tar.gz
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Protocol Buffers Java runtime. This package builds the protobuf-java 4.x
artifact needed by the HBase third-party shaded artifacts.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
mkdir protobuf-src
tar -xf %{SOURCE1} -C protobuf-src --strip-components=1 protobuf-34.0/src/google/protobuf protobuf-34.0/LICENSE
cp -p protobuf-src/LICENSE LICENSE
cat > protobuf-java.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.google.protobuf</groupId><artifactId>protobuf-java</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find com -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 11 -encoding UTF-8 -d target/classes @sources
install -d target/classes/google/protobuf
cp -p protobuf-src/src/google/protobuf/*.proto target/classes/google/protobuf/
jar --create --file target/protobuf-java.jar -C target/classes .
%mvn_artifact protobuf-java.pom target/protobuf-java.jar
%install
%mvn_install
%check
jar tf target/protobuf-java.jar | grep -Fx 'com/google/protobuf/Message.class'
jar tf target/protobuf-java.jar | grep -Fx 'google/protobuf/any.proto'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
