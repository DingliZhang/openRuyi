# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-pprint
Version:        0.9.0
Release:        %autorelease
Summary:        Pretty printer for Scala values and types
License:        MIT
URL:            https://github.com/com-lihaoyi/PPrint
VCS:            git:https://github.com/com-lihaoyi/PPrint.git
#!RemoteAsset:  sha256:484c6ed7f88b2a8dbb5f92d526b96024050161e09a6dde9b5bd76c428c39dd85
Source0:        https://codeload.github.com/com-lihaoyi/PPrint/tar.gz/refs/tags/%{version}#/scala-pprint-%{version}.tar.gz
#!RemoteAsset:  sha256:f0c12ee363d6d75bb8d8faa379d93679b4f0c6d61cc96b4fca4c4cdf23b98ac4
Source1:        https://maven.aliyun.com/repository/central/com/lihaoyi/pprint_2.13/%{version}/pprint_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.lihaoyi:fansi_2.13)
BuildRequires:  mvn(com.lihaoyi:sourcecode_2.13)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
PPrint formats Scala values as readable, syntax-highlighted text and
derives type descriptions at compile time.

%prep
%autosetup -n PPrint-%{version}
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/scala
cp -a pprint/src/. src/main/scala/
cp -a pprint/src-2/. src/main/scala/
cp -a pprint/src-2.13/. src/main/scala/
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
