# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           bnd-annotations
Version:        7.1.0
Release:        %autorelease
Summary:        Bnd annotations
License:        Apache-2.0
URL:            https://bnd.bndtools.org/
VCS:            git:https://github.com/bndtools/bnd.git
#!RemoteAsset:  sha256:a60b7ec93ec278fff28ab8c6792a8fb738e0c7c0a9f8cab22dc3730b776adb36
Source0:        %{maven_central_mirror}/biz/aQute/bnd/biz.aQute.bnd.annotation/%{version}/biz.aQute.bnd.annotation-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Compile-time annotations used by bnd and OSGi-aware libraries. This package
contains only the small annotation artifact, not the bnd build toolchain.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > biz.aQute.bnd.annotation.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>biz.aQute.bnd</groupId>
  <artifactId>biz.aQute.bnd.annotation</artifactId>
  <version>%{version}</version>
  <packaging>jar</packaging>
</project>
POM

%build
install -d target/classes
find aQute -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/biz.aQute.bnd.annotation.jar -C target/classes .
%mvn_artifact biz.aQute.bnd.annotation.pom target/biz.aQute.bnd.annotation.jar

%install
%mvn_install

%check
jar tf target/biz.aQute.bnd.annotation.jar | grep -Fx 'aQute/bnd/annotation/spi/ServiceConsumer.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
