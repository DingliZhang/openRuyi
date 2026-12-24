# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-mainargs
Version:        0.7.8
Release:        %autorelease
Summary:        Command line argument parsing for Scala
License:        MIT
URL:            https://github.com/com-lihaoyi/mainargs
VCS:            git:https://github.com/com-lihaoyi/mainargs.git
#!RemoteAsset:  sha256:ea275935c0a0c112007791f1c296d22fd2442086d495a31473f3bf15cd722080
Source0:        https://codeload.github.com/com-lihaoyi/mainargs/tar.gz/refs/tags/%{version}#/scala-mainargs-%{version}.tar.gz
#!RemoteAsset:  sha256:298abb865ab06cb1eec32405980a18c4fbaaf28441a0f7d486d8aa8d72041bba
Source1:        https://maven.aliyun.com/repository/central/com/lihaoyi/mainargs_2.13/%{version}/mainargs_2.13-%{version}.pom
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
MainArgs derives command line parsers for Scala methods and case classes.
It supports typed arguments, defaults, help text and subcommands.

%prep
%autosetup -n mainargs-%{version}
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/scala
cp -a mainargs/src/. src/main/scala/
cp -a mainargs/src-2/. src/main/scala/
cp -a mainargs/src-jvm/. src/main/scala/
# Acyclic checks the source dependency graph in the upstream build.
%pom_xpath_remove "pom:dependency[starts-with(pom:artifactId,'acyclic_')]"
sed -i '/^import acyclic.skipped$/d' src/main/scala/{Parser,ParserFor*VersionSpecific}.scala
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
%doc readme.md
%license LICENSE

%changelog
%autochangelog
