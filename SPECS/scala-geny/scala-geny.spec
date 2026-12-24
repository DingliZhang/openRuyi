# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-geny
Version:        1.1.1
Release:        %autorelease
Summary:        Scala generators and streaming interfaces
License:        MIT
URL:            https://github.com/com-lihaoyi/geny
VCS:            git:https://github.com/com-lihaoyi/geny.git
#!RemoteAsset:  sha256:2741b559a927d6b72a541717bda044aa3791548fdc21271380b841c3734ce9e8
Source0:        https://codeload.github.com/com-lihaoyi/geny/tar.gz/refs/tags/%{version}#/scala-geny-%{version}.tar.gz
#!RemoteAsset:  sha256:848f7604e685eaf2a5b11f38b8b5de06934a769f3e9d17c077260422d32ed35a
Source1:        https://maven.aliyun.com/repository/central/com/lihaoyi/geny_2.13/%{version}/geny_2.13-%{version}.pom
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
Geny provides Scala generators, readable streams and writable values for
libraries that exchange data without loading entire inputs into memory.

%prep
%autosetup -n geny-%{version}
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/scala
cp -a geny/src/. src/main/scala/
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
%doc Readme.adoc
%license LICENSE

%changelog
%autochangelog
