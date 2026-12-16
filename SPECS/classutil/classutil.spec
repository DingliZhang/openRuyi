# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           classutil
Version:        1.5.1
Release:        %autorelease
Summary:        Runtime class discovery and inspection for Scala
License:        Apache-2.0
URL:            https://github.com/bmc/classutil
VCS:            git:https://github.com/bmc/classutil.git
#!RemoteAsset:  sha256:50e82783494a633397ef28c35c6f9c40ef5ffd7d2ec934a3be20c38db257d974
Source0:        https://codeload.github.com/bmc/classutil/tar.gz/b978cdf1ace744c0c4e7551fac7ce78df966d636#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:7275dd0d13ff6acabb1eb70d3c521176d09ee603f111dde9eb22eb9a50e5cadc
Source1:        https://maven.aliyun.com/repository/central/org/clapper/classutil_2.13/%{version}/classutil_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.clapper:grizzled-scala_2.13)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.scala-lang.modules:scala-collection-compat_2.13)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
ClassUtil locates classes in class directories and archives and inspects
their methods and fields using the ASM bytecode library.

%prep
%autosetup -n classutil-b978cdf1ace744c0c4e7551fac7ce78df966d636
cp -p %{SOURCE1} pom.xml
# The upstream SBT build selects these extra sources for Scala 2.13.
cp -a src/main/scala-2.13/. src/main/scala/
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
%license LICENSE.md

%changelog
%autochangelog
