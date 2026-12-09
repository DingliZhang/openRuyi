# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           spotbugs-annotations
Version:        4.9.3
Release:        %autorelease
Summary:        SpotBugs annotations
License:        LGPL-2.1-only
URL:            https://spotbugs.github.io/
VCS:            git:https://github.com/spotbugs/spotbugs.git
#!RemoteAsset:  sha256:990ad9f3500499a99466b7c1e01284f4f41d1499358e7dc38c8defc59dab114c
Source0:        %{maven_central_mirror}/com/github/spotbugs/spotbugs-annotations/%{version}/spotbugs-annotations-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.google.code.findbugs:jsr305)

%description
Annotations used to suppress or document static analysis findings.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > spotbugs-annotations.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.github.spotbugs</groupId>
  <artifactId>spotbugs-annotations</artifactId>
  <version>%{version}</version>
  <packaging>jar</packaging>
  <dependencies>
    <dependency>
      <groupId>com.google.code.findbugs</groupId>
      <artifactId>jsr305</artifactId>
      <version>3.0.2</version>
    </dependency>
  </dependencies>
</project>
POM

%build
install -d target/classes
find edu -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -cp /usr/share/java/jsr305/jsr305.jar -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/spotbugs-annotations.jar -C target/classes .
%mvn_artifact spotbugs-annotations.pom target/spotbugs-annotations.jar

%install
%mvn_install

%check
jar tf target/spotbugs-annotations.jar | grep -Fx 'edu/umd/cs/findbugs/annotations/Nullable.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
