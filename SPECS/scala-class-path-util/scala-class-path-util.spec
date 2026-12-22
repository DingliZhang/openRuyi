# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-class-path-util
Version:        0.1.4
Release:        %autorelease
Summary:        Class path inspection utilities for Scala
License:        Apache-2.0
URL:            https://github.com/coursier/class-path-util
VCS:            git:https://github.com/coursier/class-path-util.git
#!RemoteAsset:  sha256:399b4445694f0d0ce541bf8a23ba17978c7fe146c8b7e617c57e9628dda8faed
Source0:        https://codeload.github.com/coursier/class-path-util/tar.gz/refs/tags/v%{version}#/scala-class-path-util-%{version}.tar.gz
#!RemoteAsset:  sha256:2ee3c6c6f310767d670e8fddb22e212f79095d464e8576635b8bf4eaab56fae2
Source1:        https://maven.aliyun.com/repository/central/io/get-coursier/class-path-util_2.13/%{version}/class-path-util_2.13-%{version}.pom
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
ClassPathUtil reads JVM class paths, expands system properties and resolves
wildcard entries to the matching JAR files.

%prep
%autosetup -n class-path-util-%{version}
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/scala
cp -a coursier/. src/main/scala/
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
