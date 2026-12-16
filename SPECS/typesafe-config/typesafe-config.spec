# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           typesafe-config
Version:        1.4.5
Release:        %autorelease
Summary:        Configuration library for JVM applications
License:        Apache-2.0
URL:            https://github.com/lightbend/config
VCS:            git:https://github.com/lightbend/config.git
#!RemoteAsset:  sha256:baa554b7d49981f62b38f06bf36c947971e12060e4160ade6d7f761e16d8d735
Source0:        https://codeload.github.com/lightbend/config/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:ff3255eec0ec8bd5f0653738ec1b48342a6a90e3d4eac7a56f904c6ae2e12ed5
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
