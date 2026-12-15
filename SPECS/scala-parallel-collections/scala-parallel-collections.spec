# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact %{name}_2.13

Name:           scala-parallel-collections
Version:        1.2.0
Release:        %autorelease
Summary:        Parallel collections for Scala
License:        Apache-2.0
URL:            https://github.com/scala/scala-parallel-collections
VCS:            git:https://github.com/scala/scala-parallel-collections.git
#!RemoteAsset:  sha256:c3de71915ff35e48d5ce47c704cc716f56d4cb329b8ecc064b7631b9a9f0f9f5
Source0:        https://codeload.github.com/scala/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
#!RemoteAsset:  sha256:8f32bc145017101431b35d58a4ef37740f4e97d1351272dbb73f682a4f2e4c9e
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
scalac -J-Xmx1g -release:8 -encoding UTF-8 -Werror -d target/classes @main.sources

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
