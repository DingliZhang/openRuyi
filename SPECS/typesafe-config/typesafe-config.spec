# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           typesafe-config
Version:        1.4.10
Release:        %autorelease
Summary:        Configuration library for JVM applications
License:        Apache-2.0
URL:            https://github.com/lightbend/config
VCS:            git:https://github.com/lightbend/config.git
#!RemoteAsset:  sha256:0541e08316021967d9109ccf50ffc1c8ed499c3f5d65bfe44896c9d9c6f178cc
Source0:        https://codeload.github.com/lightbend/config/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:b21c3f04f4a9b66bed9de7183a5e458ae28802b6fc532c5e3d2355a1ab68b493
Source1:        https://maven.aliyun.com/repository/central/com/typesafe/config/%{version}/config-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Typesafe Config loads and merges HOCON, JSON and Java properties files
and resolves configuration substitutions.

%prep
%autosetup -n config-%{version}
cp -p %{SOURCE1} pom.xml
mv config/src .
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
    <extensions>true</extensions>
    <configuration>
      <instructions>
        <Automatic-Module-Name>typesafe.config</Automatic-Module-Name>
        <Export-Package>com.typesafe.config.*;version=%{version}</Export-Package>
      </instructions>
    </configuration>'

%files -f .mfiles
%doc README.md HOCON.md
%license LICENSE-2.0.txt

%changelog
%autochangelog
