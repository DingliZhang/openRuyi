# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-collection-compat
Version:        2.14.0
Release:        %autorelease
Summary:        Collection compatibility API for Scala
License:        Apache-2.0
URL:            https://github.com/scala/scala-collection-compat
VCS:            git:https://github.com/scala/scala-collection-compat.git
#!RemoteAsset:  sha256:00a9028bc9a45a58700aff72e415b9691aaa194a96ee7423e559a2e7036e0485
Source0:        https://codeload.github.com/scala/scala-collection-compat/tar.gz/refs/tags/v%{version}#/scala-collection-compat-%{version}.tar.gz
#!RemoteAsset:  sha256:96f60b6eaec03738935227ea27227f991d47db10db65afacaa5a9594d5122ac7
Source1:        https://maven.aliyun.com/repository/central/org/scala-lang/modules/scala-collection-compat_2.13/%{version}/scala-collection-compat_2.13-%{version}.pom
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
The collection compatibility module supplies the Scala 2.13 aliases and
adapters used by libraries that support multiple Scala releases.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/scala
cp -a compat/src/main/scala-2.13/. src/main/scala/
%pom_xpath_remove "pom:dependency[pom:scope='test']"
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
%license LICENSE NOTICE

%changelog
%autochangelog
