# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           leveldbjni
Version:        1.8
Release:        %autorelease
Summary:        LevelDB JNI and pure Java implementation classes
License:        Apache-2.0
URL:            https://github.com/fusesource/leveldbjni
VCS:            git:https://github.com/fusesource/leveldbjni.git
#!RemoteAsset:  sha256:514a77a88aca4a07ba345d5f0a11d0cd8dc128a67e04cf62f8f00d41141b6c9f
Source0:        %{maven_central_mirror}/org/fusesource/leveldbjni/leveldbjni-all/%{version}/leveldbjni-all-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
LevelDB JNI API classes bundled with the pure Java IQ80 LevelDB
implementation. This reduced package is built from upstream Java sources and
does not include the platform-specific JNI native library; features that use
the stock pure Java implementation remain available, while callers that force
the JNI factory require a future native subpackage.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > leveldbjni-all.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.fusesource.leveldbjni</groupId>
  <artifactId>leveldbjni-all</artifactId>
  <version>%{version}</version>
  <packaging>jar</packaging>
</project>
POM

%build
install -d target/classes
find org -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/leveldbjni-all.jar -C target/classes .
%mvn_artifact leveldbjni-all.pom target/leveldbjni-all.jar

%install
%mvn_install

%check
jar tf target/leveldbjni-all.jar | grep -Fx 'org/fusesource/leveldbjni/JniDBFactory.class'
jar tf target/leveldbjni-all.jar | grep -Fx 'org/iq80/leveldb/impl/Iq80DBFactory.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
