# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           grizzled-scala
Version:        4.10.0
Release:        %autorelease
Summary:        General purpose utilities for Scala
License:        BSD-3-Clause
URL:            https://github.com/bmc/grizzled-scala
VCS:            git:https://github.com/bmc/grizzled-scala.git
# The Scala 2.13 release is identified by build.sbt in this commit.
%global commit  79dff62c3ef1f173a97a26ccbe9247e82d05b4cd
#!RemoteAsset:  sha256:77f5c48703a23f49469ce7ca5a906e518b79a384298fd6d428d9ec21cff5e4ff
Source0:        https://codeload.github.com/bmc/grizzled-scala/tar.gz/%{commit}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:35a5e8f8413cdcc80ffb04af598c72f08fb139c6400de0e2a56b05942f5d32e3
Source1:        https://maven.aliyun.com/repository/central/org/clapper/grizzled-scala_2.13/%{version}/grizzled-scala_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang.modules:scala-collection-compat_2.13)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
Grizzled Scala supplies collection helpers, file utilities and parsers
for the Scala standard library.

%prep
%autosetup -n grizzled-scala-%{commit}
cp -p %{SOURCE1} pom.xml
# The upstream SBT build selects these extra sources for Scala 2.13.
cp -a src/main/scala-2.13/. src/main/scala/
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
%pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version"
%pom_add_plugin net.alchim31.maven:scala-maven-plugin . '
    <configuration><recompileMode>all</recompileMode></configuration>
    <executions>
        <execution>
            <phase>compile</phase>
            <goals><goal>compile</goal></goals>
        </execution>
    </executions>'

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
