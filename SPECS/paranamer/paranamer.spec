# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           paranamer
Version:        2.8
Release:        %autorelease
Summary:        ParaNamer parameter name discovery library
License:        BSD-3-Clause
URL:            https://github.com/paul-hammant/paranamer
VCS:            git:https://github.com/paul-hammant/paranamer.git
#!RemoteAsset:  sha256:8a4bfc21755c36ccdd70f96d7ab891d842d5aebd6afa1b74e0efc6441e3df39c
Source0:        %{maven_central_mirror}/com/thoughtworks/paranamer/paranamer/%{version}/paranamer-%{version}-sources.jar
Source1:        LICENSE.txt
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(javax.inject:javax.inject)

%description
ParaNamer discovers constructor and method parameter names using reflection,
bytecode reading, or source metadata.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE.txt
cat > paranamer.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.thoughtworks.paranamer</groupId>
  <artifactId>paranamer</artifactId>
  <version>%{version}</version>
  <packaging>jar</packaging>
  <dependencies>
    <dependency><groupId>javax.inject</groupId><artifactId>javax.inject</artifactId><version>1.0.5</version><optional>true</optional></dependency>
  </dependencies>
</project>
POM

%build
install -d target/classes
find com -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -cp "$(xmvn-resolve javax.inject:javax.inject)" -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/paranamer.jar -C target/classes .
%mvn_artifact paranamer.pom target/paranamer.jar

%install
%mvn_install

%check
jar tf target/paranamer.jar | grep -Fx 'com/thoughtworks/paranamer/BytecodeReadingParanamer.class'

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
