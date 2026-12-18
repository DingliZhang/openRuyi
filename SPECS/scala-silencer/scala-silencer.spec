# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-silencer
Version:        1.7.19
Release:        %autorelease
Summary:        Warning suppression annotations and compiler plugin for Scala
License:        Apache-2.0
URL:            https://github.com/ghik/silencer
VCS:            git:https://github.com/ghik/silencer.git
#!RemoteAsset:  sha256:2dfa72a850aa757639e7c6718b8c91a43566a9a65be2833e9af82b09845a2caa
Source0:        https://codeload.github.com/ghik/silencer/tar.gz/refs/tags/v%{version}@2.13.18#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:64626a3ec44c0be359b56aececda60185d68eca347b2b11bd74dfd2444e91811
Source1:        https://maven.aliyun.com/repository/central/com/github/ghik/silencer-lib_2.13.18/%{version}/silencer-lib_2.13.18-%{version}.pom
#!RemoteAsset:  sha256:3991ecc1d8e81a3d7ef65c0991b9730f7b979fbb248c9d30c546c3f8e0b393a4
Source2:        https://maven.aliyun.com/repository/central/com/github/ghik/silencer-plugin_2.13.18/%{version}/silencer-plugin_2.13.18-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
Silencer supports selective warning suppression in Scala sources. It
provides the annotation library and its Scala compiler plugin.

%prep
%autosetup -n silencer-%{version}-2.13.18
# Reproduce the upstream Scala source sets using the distribution compiler.
cat >pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.openruyi.build</groupId>
  <artifactId>%{name}-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>silencer-lib</module>
    <module>silencer-plugin</module>
  </modules>
</project>
POM
%mvn_package :%{name}-reactor __noinstall
for set in scala-2.12-13 scala-2.13; do
    cp -a "silencer-plugin/src/main/$set/." silencer-plugin/src/main/scala/
done
cp -p %{SOURCE1} silencer-lib/pom.xml
cp -p %{SOURCE2} silencer-plugin/pom.xml
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in silencer-lib silencer-plugin; do
    %pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version" "$module"
    %pom_add_plugin net.alchim31.maven:scala-maven-plugin "$module" '
        <configuration><recompileMode>all</recompileMode></configuration>
        <executions>
            <execution>
                <phase>compile</phase>
                <goals><goal>compile</goal></goals>
            </execution>
        </executions>'
done

%files -f .mfiles
%doc README.md
%license license.txt

%changelog
%autochangelog
