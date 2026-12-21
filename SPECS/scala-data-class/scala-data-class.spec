# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-data-class
Version:        0.3.2
Release:        %autorelease
Summary:        Macro annotations for Scala value classes
License:        Apache-2.0
URL:            https://github.com/alexarchambault/data-class
VCS:            git:https://github.com/alexarchambault/data-class.git
#!RemoteAsset:  sha256:a4c22d2991bc7895225ed8f494e8ebd7510c645f96471326689c29c21d6b778f
Source0:        https://codeload.github.com/alexarchambault/data-class/tar.gz/refs/tags/v%{version}#/scala-data-class-%{version}.tar.gz
#!RemoteAsset:  sha256:8834a47012cd2dd2b48731e2432f5c2e4636899473b7bb5a6e6d639390853e88
Source1:        https://maven.aliyun.com/repository/central/io/github/alexarchambault/data-class_2.13/%{version}/data-class_2.13-%{version}.pom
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
Data-class generates constructors, copy methods, equality and field
accessors at compile time while allowing binary-compatible API evolution.

%prep
%autosetup -n data-class-%{version}
cp -p %{SOURCE1} pom.xml
%pom_xpath_remove "pom:dependency[pom:scope='test']"
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
%pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version"
%pom_add_plugin net.alchim31.maven:scala-maven-plugin . '
    <configuration>
        <recompileMode>all</recompileMode>
        <args><arg>-Ymacro-annotations</arg></args>
    </configuration>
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
