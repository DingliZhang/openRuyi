# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           coursier-versions
Version:        0.7.0
Release:        %autorelease
Summary:        Version ordering and constraints for Coursier
License:        Apache-2.0
URL:            https://github.com/coursier/versions
VCS:            git:https://github.com/coursier/versions.git
#!RemoteAsset:  sha256:5905799b72845b4e4c6f5ce123e8b854134c4342d991ef3d7d2d0f8355515e44
Source0:        https://codeload.github.com/coursier/versions/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:0b9580cf79a9aa679964c09d8f587b83fc57ec20516be1db280081446662dbfc
Source1:        https://maven.aliyun.com/repository/central/io/get-coursier/versions_2.13/%{version}/versions_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
The Coursier versions library compares Maven and Scala versions,
parses intervals and reconciles dependency constraints.

%prep
%autosetup -n versions-%{version}
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/scala
cp -a versions/shared/src/. versions/jvm/src/. src/main/scala/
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
