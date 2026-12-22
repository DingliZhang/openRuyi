# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-pprint
Version:        0.9.6
Release:        %autorelease
Summary:        Pretty printer for Scala values and types
License:        MIT
URL:            https://github.com/com-lihaoyi/PPrint
VCS:            git:https://github.com/com-lihaoyi/PPrint.git
#!RemoteAsset:  sha256:8ee7c9a4ed1ad07b5e5250f83be2aa924fb8f17a5685176be07515d2c6f05d7f
Source0:        https://codeload.github.com/com-lihaoyi/PPrint/tar.gz/refs/tags/%{version}#/scala-pprint-%{version}.tar.gz
#!RemoteAsset:  sha256:7dacaaa636a47f471e87c0ac7fe8ddd67f04b56ef373175f9303fdb8242b348f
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
