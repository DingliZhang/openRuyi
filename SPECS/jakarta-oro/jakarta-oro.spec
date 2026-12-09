# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           jakarta-oro
Version:        2.0.8
Release:        %autorelease
Summary:        Jakarta Oro regular expression library
License:        Apache-1.1
URL:            https://jakarta.apache.org/oro/
VCS:            git:https://github.com/apache/jakarta-oro.git
#!RemoteAsset:  sha256:b4c4929e937d0464807f4a17e3a0f46f69148514edb303981a41b3e5b2a815d2
Source0:        %{maven_central_mirror}/oro/oro/%{version}/oro-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Jakarta Oro is a legacy text processing library providing Perl, Awk, and glob
regular expression interfaces.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > oro.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>oro</groupId>
  <artifactId>oro</artifactId>
  <version>%{version}</version>
  <packaging>jar</packaging>
</project>
POM

%build
install -d target/classes
find org -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/oro.jar -C target/classes .
%mvn_artifact oro.pom target/oro.jar

%install
%mvn_install

%check
jar tf target/oro.jar | grep -Fx 'org/apache/oro/text/regex/Perl5Compiler.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
