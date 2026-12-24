# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-fansi
Version:        0.5.1
Release:        %autorelease
Summary:        ANSI terminal text formatting for Scala
License:        MIT
URL:            https://github.com/com-lihaoyi/Fansi
VCS:            git:https://github.com/com-lihaoyi/Fansi.git
#!RemoteAsset:  sha256:810629c0684d2c6dca7ae10f2c82899108599a11c08e3f10f48d52a08d990208
Source0:        https://codeload.github.com/com-lihaoyi/Fansi/tar.gz/refs/tags/%{version}#/scala-fansi-%{version}.tar.gz
#!RemoteAsset:  sha256:bbe8185f4ecc1e3eb875d15f966aa0a5a3614eec23dbc7054c5b814712d1ecbe
Source1:        https://maven.aliyun.com/repository/central/com/lihaoyi/fansi_2.13/%{version}/fansi_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.lihaoyi:sourcecode_2.13)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
Fansi represents styled text and converts colors, decorations and terminal
escape sequences to and from ordinary Scala strings.

%prep
%autosetup -n fansi-%{version}
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/scala
cp -a fansi/src/. src/main/scala/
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
