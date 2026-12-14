# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact %{name}_2.12

Name:           utest
Version:        0.6.4
Release:        %autorelease
Summary:        Lightweight test framework for Scala
License:        MIT
URL:            https://github.com/com-lihaoyi/utest
VCS:            git:https://github.com/com-lihaoyi/utest.git
#!RemoteAsset:  sha256:a1c684ad62bec1ae18e2edcbf96dcc5f0a8770e7348c68bca8ec9ceb675dcf00
Source0:        https://codeload.github.com/com-lihaoyi/utest/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:90023c719366ecaace906e3700331c1ecb78d9860f2a9d6be4db1197c7a47ffb
Source1:        https://maven.aliyun.com/repository/central/com/lihaoyi/%{artifact}/%{version}/%{artifact}-%{version}.pom
# The release declares MIT in build.sbt. Upstream added the text in PR 331.
#!RemoteAsset:  sha256:914b6e7dc9a40c1470e85bc0154b0ed3574a0bc029d3f70b3199ee0324e72118
Source2:        https://raw.githubusercontent.com/com-lihaoyi/utest/d2f5282551be0b4501304facfba4bef29ca9337f/LICENSE#/%{name}-LICENSE
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -DskipTests

BuildRequires:  maven-local
BuildRequires:  mvn(org.scala-js:scalajs-stubs_2.12)
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.12)
BuildRequires:  mvn(org.scala-lang:scala-library:2.12)
BuildRequires:  mvn(org.scala-lang:scala-reflect:2.12)
BuildRequires:  mvn(org.scala-sbt:test-interface)

%description
uTest provides nested test suites, assertions, asynchronous test execution
and integration with the sbt testing interface. This package contains the
JVM implementation for Scala 2.12.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} LICENSE
%pom_xpath_set 'pom:dependency[pom:groupId="org.scala-lang"]/pom:version' 2.12

%build -p
mkdir -p target/classes
find utest/{shared,jvm}/src/main/scala -name '*.scala' | LC_ALL=C sort > main.sources
cp=$(xmvn-resolve -c org.scala-lang:scala-reflect:2.12 org.scala-js:scalajs-stubs_2.12 org.scala-sbt:test-interface)
scalac-2.12 -release:8 -opt:l:method -encoding UTF-8 -classpath "$cp" -d target/classes @main.sources

%files -f .mfiles
%doc readme.md
%license LICENSE

%changelog
%autochangelog
