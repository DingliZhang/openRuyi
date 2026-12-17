# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-sourcecode
Version:        0.4.4
Release:        %autorelease
Summary:        Scala macros for source locations and names
License:        MIT
URL:            https://github.com/com-lihaoyi/sourcecode
VCS:            git:https://github.com/com-lihaoyi/sourcecode.git
#!RemoteAsset:  sha256:5b88e8d9885d5968d360acabfa05c0b0d602dec70e495efda5482d2cc0ad3d1f
Source0:        https://codeload.github.com/com-lihaoyi/sourcecode/tar.gz/refs/tags/%{version}#/scala-sourcecode-%{version}.tar.gz
#!RemoteAsset:  sha256:4220d9574f0c6b6a8e2374bd2d704d49dceade23f84954557a808a003a45fd99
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
