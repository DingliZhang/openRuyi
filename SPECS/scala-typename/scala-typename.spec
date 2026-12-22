# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-typename
Version:        1.1.2
Release:        %autorelease
Summary:        Compile-time type names for Scala
License:        MIT
URL:            https://github.com/tpolecat/typename
VCS:            git:https://github.com/tpolecat/typename.git
#!RemoteAsset:  sha256:083242fe1c2dbf0f6c90b70f8a364d3fb402c752fcac3c9d4b95cabdc2ec698d
Source0:        https://codeload.github.com/tpolecat/typename/tar.gz/refs/tags/v%{version}#/scala-typename-%{version}.tar.gz
#!RemoteAsset:  sha256:1d6f4366a04ffe6a8dbfc2e529ccf84a5cc4e213aaf66c5d0ddde82691cbcd60
Source1:        https://maven.aliyun.com/repository/central/org/tpolecat/typename_2.13/%{version}/typename_2.13-%{version}.pom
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
TypeName derives a textual representation of a Scala type at compile time.
Its instances let applications report type names without runtime reflection.

%prep
%autosetup -n typename-%{version}
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/scala
cp -a typename/src/main/scala/. src/main/scala/
cp -a typename/src/main/scala-2/. src/main/scala/
%pom_xpath_remove "pom:dependency[pom:scope='test']"
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
%pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version"
%pom_add_plugin net.alchim31.maven:scala-maven-plugin . '
    <configuration>
        <recompileMode>all</recompileMode>
        <args><arg>-language:experimental.macros</arg></args>
    </configuration>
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
