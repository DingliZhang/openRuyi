# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           grizzled-scala
Version:        4.9.3
Release:        %autorelease
Summary:        General purpose utilities for Scala
License:        BSD-3-Clause
URL:            https://github.com/bmc/grizzled-scala
VCS:            git:https://github.com/bmc/grizzled-scala.git
#!RemoteAsset:  sha256:6c74577b43dc3bc06ad5773a4b9e5ca7be22fe2a1d7325dc8181ca5438a46dc9
Source0:        https://codeload.github.com/bmc/grizzled-scala/tar.gz/refs/tags/release-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:b38738025cf247af58699d60725f1959d8983bc90801ea95618e2a2f7df4dd12
Source1:        https://maven.aliyun.com/repository/central/org/clapper/grizzled-scala_2.13/%{version}/grizzled-scala_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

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
%autosetup -n grizzled-scala-release-%{version}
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
