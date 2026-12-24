# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-sourcecode
Version:        0.4.6
Release:        %autorelease
Summary:        Scala macros for source locations and names
License:        MIT
URL:            https://github.com/com-lihaoyi/sourcecode
VCS:            git:https://github.com/com-lihaoyi/sourcecode.git
#!RemoteAsset:  sha256:e1cc5a8bf2db339f648b5cc5202579251679bc3f4b8d2a588bdbfe6b62fc081b
Source0:        https://codeload.github.com/com-lihaoyi/sourcecode/tar.gz/refs/tags/%{version}#/scala-sourcecode-%{version}.tar.gz
#!RemoteAsset:  sha256:03e004d5a2f4150b2b3228c0a99f0221ad1efae463ba0de3b6cf539a087d15fc
Source1:        https://maven.aliyun.com/repository/central/com/lihaoyi/sourcecode_2.13/%{version}/sourcecode_2.13-%{version}.pom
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
Sourcecode supplies Scala macros that capture file names, line numbers,
enclosing definitions and expression text at compile time.

%prep
%autosetup -n sourcecode-%{version}
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/scala
cp -a sourcecode/src/. src/main/scala/
cp -a sourcecode/src-2/. src/main/scala/
cp -a sourcecode/src-jvm/. src/main/scala/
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
