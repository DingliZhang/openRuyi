# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact %{name}_2.13

Name:           scala-parallel-collections
Version:        1.3.0
Release:        %autorelease
Summary:        Parallel collections for Scala
License:        Apache-2.0
URL:            https://github.com/scala/scala-parallel-collections
VCS:            git:https://github.com/scala/scala-parallel-collections.git
#!RemoteAsset:  sha256:ca300a5637400fd272af6d02c3a2d153cb481f98fc5c2f7bd92c21e97d663a28
Source0:        https://codeload.github.com/scala/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
#!RemoteAsset:  sha256:6d20f881c0105e0c5a53ba13fb323058799863ef98d1359ad73e9e66ddd5696b
Source1:        https://maven.aliyun.com/repository/central/org/scala-lang/modules/%{artifact}/%{version}/%{artifact}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
Scala parallel collections provide parallel implementations of sequences,
sets and maps and conversions to and from standard Scala collections.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
%pom_add_plugin :maven-jar-plugin . '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>scala.collection.parallel</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'

%build -p
mkdir -p target/classes src/main/resources/META-INF
cp -p LICENSE NOTICE src/main/resources/META-INF/
find core/src/main/scala -name '*.scala' | LC_ALL=C sort > main.sources
scalac -J-Xmx1g -Xsource:3 -Wconf:cat=scala3-migration:silent -release:8 -encoding UTF-8 -Werror -d target/classes @main.sources

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
