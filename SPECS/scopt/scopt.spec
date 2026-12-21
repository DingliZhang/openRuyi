# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scopt
Version:        4.2.0
Release:        %autorelease
Summary:        Command line option parser for Scala
License:        MIT
URL:            https://github.com/scopt/scopt
VCS:            git:https://github.com/scopt/scopt.git
#!RemoteAsset:  sha256:8221993a42aedb7d358895c31ef2926c563683b11cbc3ff104a8c5d706f2deef
Source0:        https://codeload.github.com/scopt/scopt/tar.gz/refs/tags/v%{version}#/scopt-%{version}.tar.gz
#!RemoteAsset:  sha256:cba4673512af4e100e99e0537850cf55cca70305de023118fb5a744a8d54f6d5
Source1:        https://maven.aliyun.com/repository/central/com/github/scopt/scopt_2.13/%{version}/scopt_2.13-%{version}.pom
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
scopt provides a type-safe Scala API for defining command line options,
parsing arguments and generating usage text.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
# The JVM parser combines the shared options API and JVM-specific readers.
mkdir -p src/main
cp -a shared/src/main/scala src/main/
cp -a jvm/src/main/scala/. src/main/scala/
# Scala 2.13 requires dot syntax when calling required() without arguments.
sed -i 's/makeDef(Arg, name) required()/makeDef[A](Arg, name).required()/' src/main/scala/scopt/options.scala
%pom_xpath_remove "pom:dependency[pom:scope='test']"
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
%pom_xpath_set "pom:dependency[pom:artifactId='scala-library']/pom:version" "$scala_version"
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
