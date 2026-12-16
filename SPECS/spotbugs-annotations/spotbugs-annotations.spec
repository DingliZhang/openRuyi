# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           spotbugs-annotations
Version:        4.10.5
Release:        %autorelease
Summary:        Java annotations for SpotBugs analysis
License:        LGPL-2.1-or-later
URL:            https://spotbugs.github.io/
VCS:            git:https://github.com/spotbugs/spotbugs.git
#!RemoteAsset:  sha256:f3295529934ed258c26cc8ab0a9af73a32ad25ddc5c9a34b54c3cad644c27be8
Source0:        https://codeload.github.com/spotbugs/spotbugs/tar.gz/refs/tags/%{version}#/spotbugs-%{version}.tar.gz
#!RemoteAsset:  sha256:6c33a7bdd1152db96d57b10659c29df5cb2ca32032698b7e58486783269973ef
Source1:        https://maven.aliyun.com/repository/central/com/github/spotbugs/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)

%description
SpotBugs annotations describe intended null handling, resource lifetimes
and other contracts that can be checked by the SpotBugs analyzer.

%prep
%setup -q -T -c
tar -xf %{SOURCE0} --strip-components=1 spotbugs-%{version}/%{name} spotbugs-%{version}/LICENSE
mv %{name}/src %{name}/README.md .
cp -p %{SOURCE1} pom.xml
%pom_add_plugin :maven-jar-plugin . '
  <configuration>
    <archive>
      <manifestEntries>
        <Automatic-Module-Name>com.github.spotbugs.annotations</Automatic-Module-Name>
        <Bundle-ManifestVersion>2</Bundle-ManifestVersion>
        <Bundle-Name>%{name}</Bundle-Name>
        <Bundle-SymbolicName>%{name}</Bundle-SymbolicName>
        <Bundle-Version>%{version}</Bundle-Version>
        <Bundle-RequiredExecutionEnvironment>JavaSE-1.8</Bundle-RequiredExecutionEnvironment>
        <Export-Package>edu.umd.cs.findbugs.annotations</Export-Package>
        <Import-Package>javax.annotation,javax.annotation.meta</Import-Package>
      </manifestEntries>
    </archive>
  </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
