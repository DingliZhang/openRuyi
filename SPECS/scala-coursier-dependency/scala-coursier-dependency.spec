# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-coursier-dependency
Version:        0.3.2
Release:        %autorelease
Summary:        Dependency coordinates and parser for Scala
License:        Apache-2.0
URL:            https://github.com/coursier/dependency
VCS:            git:https://github.com/coursier/dependency.git
#!RemoteAsset:  sha256:83f8a7a5d91ded921afc396850135e4ff405e6e83bd8ae23642c1d3da636fb6c
Source0:        https://codeload.github.com/coursier/dependency/tar.gz/refs/tags/v%{version}#/scala-coursier-dependency-%{version}.tar.gz
#!RemoteAsset:  sha256:482b1fc05ddebb9b2ea79888144785b6f912aafe6afbfda1e7dcdb0c0608ed8b
Source1:        https://maven.aliyun.com/repository/central/io/get-coursier/dependency_2.13/%{version}/dependency_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
The dependency library parses module names, Scala version suffixes,
version constraints and attributes used in Coursier dependency coordinates.

%prep
%autosetup -n dependency-%{version}
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/scala
cp -a dependency/shared/src/main/scala/. src/main/scala/
cp -a dependency/shared/src/main/scala-2/. src/main/scala/
cp -a dependency/shared/src/main/scala-2.13/. src/main/scala/
# Coursier uses this parser to build its Java API. The dependency-interface
# adapter needs that API and is built with coursier-interface from this tag.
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
%license LICENSE

%changelog
%autochangelog
