# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-requests
Version:        0.9.0
Release:        %autorelease
Summary:        HTTP client for Scala
License:        MIT
URL:            https://github.com/com-lihaoyi/requests-scala
VCS:            git:https://github.com/com-lihaoyi/requests-scala.git
#!RemoteAsset:  sha256:cebd6c773b207d63918806ee758f703f58e939715a253a2de5a648464baacedf
Source0:        https://codeload.github.com/com-lihaoyi/requests-scala/tar.gz/refs/tags/%{version}#/scala-requests-%{version}.tar.gz
#!RemoteAsset:  sha256:b205cc21f3cfa3bc4f1a3b53531b2492c98586f7de6038510b3c20d13804b847
Source1:        https://maven.aliyun.com/repository/central/com/lihaoyi/requests_2.13/%{version}/requests_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.lihaoyi:geny_2.13)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
Requests provides Scala APIs for sending HTTP requests, supplying request
bodies, handling responses and streaming data through Geny.

%prep
%autosetup -n requests-scala-%{version}
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/scala
cp -a requests/src/. src/main/scala/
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
%doc readme.md
%license LICENSE

%changelog
%autochangelog
