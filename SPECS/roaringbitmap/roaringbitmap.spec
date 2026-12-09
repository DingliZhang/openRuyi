# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           roaringbitmap
Version:        1.3.0
Release:        %autorelease
Summary:        Compressed bitmap data structure for Java
License:        Apache-2.0
URL:            https://github.com/RoaringBitmap/RoaringBitmap
VCS:            git:https://github.com/RoaringBitmap/RoaringBitmap.git
#!RemoteAsset:  sha256:bb6253b3792761e5a92e5b985f7ced6a3690f1ff3a5818d30785a624c0307e19
Source0:        %{maven_central_mirror}/org/roaringbitmap/RoaringBitmap/%{version}/RoaringBitmap-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
RoaringBitmap is a compressed integer bitmap data structure used by Spark and
other data-processing systems.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > RoaringBitmap.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.roaringbitmap</groupId>
  <artifactId>RoaringBitmap</artifactId>
  <version>%{version}</version>
  <packaging>jar</packaging>
</project>
POM

%build
install -d target/classes
find org -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/RoaringBitmap.jar -C target/classes .
%mvn_artifact RoaringBitmap.pom target/RoaringBitmap.jar

%install
%mvn_install

%check
jar tf target/RoaringBitmap.jar | grep -Fx 'org/roaringbitmap/RoaringBitmap.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
