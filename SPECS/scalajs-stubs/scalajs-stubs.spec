# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact %{name}_2.12

Name:           scalajs-stubs
Version:        0.6.22
Release:        %autorelease
Summary:        Scala.js annotations and test reflection macros for JVM builds
License:        BSD-3-Clause
URL:            https://www.scala-js.org/
VCS:            git:https://github.com/scala-js/scala-js.git
#!RemoteAsset:  sha256:a0fb260a27914ecf74668eb5d302ebe1f05b9cdb179c5c0cca1c1f321483dc08
Source0:        https://codeload.github.com/scala-js/scala-js/tar.gz/refs/tags/v%{version}#/scala-js-v%{version}.tar.gz
#!RemoteAsset:  sha256:b1f95ec46b1ab890b21b465d7fa27ab38998e57f764e3c204f253db464824b4b
Source1:        https://maven.aliyun.com/repository/central/org/scala-js/%{artifact}/%{version}/%{artifact}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.12)
BuildRequires:  mvn(org.scala-lang:scala-library:2.12)
BuildRequires:  mvn(org.scala-lang:scala-reflect:2.12)

%description
The JVM module from Scala.js supplies annotations used by shared sources
and macros for loading Scala test suites with the JVM class loader.
The 0.6 series includes the TestUtils macros used by uTest.

%prep
%autosetup -n scala-js-%{version}
cp -p %{SOURCE1} pom.xml
%pom_xpath_set 'pom:dependency[pom:groupId="org.scala-lang"]/pom:version' 2.12

%build -p
mkdir -p target/classes
find stubs/src/main/scala -name '*.scala' | LC_ALL=C sort > main.sources
scalac-2.12 -release:8 -encoding UTF-8 -classpath "$(xmvn-resolve org.scala-lang:scala-reflect:2.12)" \
    -d target/classes @main.sources

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
