# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           portable-scala-reflect
Version:        1.1.3
Release:        %autorelease
Summary:        Portable reflection API for Scala
License:        BSD-3-Clause
URL:            https://github.com/portable-scala/portable-scala-reflect
VCS:            git:https://github.com/portable-scala/portable-scala-reflect.git
#!RemoteAsset:  sha256:ced7e8b6465fe37c1bedb0572d5ee71f9cb924037ff262512f01b3753e70c43e
Source0:        https://codeload.github.com/portable-scala/portable-scala-reflect/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:0501f0ba13d7b3ff16c32e2888257201c98db684c7f48b377518705681314c9b
Source1:        https://maven.aliyun.com/repository/central/org/portable-scala/portable-scala-reflect_2.13/%{version}/portable-scala-reflect_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
The JVM implementation of Portable Scala Reflect lets Scala applications
discover annotated classes and load modules by their fully qualified names.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
mv jvm/src .
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
%pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version"
%pom_add_plugin net.alchim31.maven:scala-maven-plugin . '
    <configuration><recompileMode>all</recompileMode></configuration>
    <executions>
      <execution><phase>compile</phase><goals><goal>compile</goal></goals></execution>
    </executions>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
