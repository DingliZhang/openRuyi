# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           fastutil
Version:        8.5.19
Release:        %autorelease
Summary:        Type-specific Java collections and utilities
License:        Apache-2.0
URL:            https://fastutil.di.unimi.it/
VCS:            git:https://github.com/vigna/fastutil.git
#!RemoteAsset:  sha256:7f7578c0aff1bfc96f0b3838a1e681eeafefc0616389b2a21c6dbae95a3570a9
Source0:        https://codeload.github.com/vigna/fastutil/tar.gz/refs/tags/%{version}#/fastutil-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.fork=true
BuildOption(build):  -Dmaven.compiler.maxmem=3072m

BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Fastutil extends the Java Collections Framework with specialized maps,
sets, lists and queues for primitive values and objects. It also provides
sorting, large arrays and binary input and output utilities.

%prep
%autosetup
rm -f bnd/*.jar lib/*.jar
# Generate the complete set of primitive and object specializations.
%make_build sources CC=gcc
sed 's/@VERSION@/%{version}/g' pom-model.xml > pom.xml
%pom_remove_dep junit:junit
%pom_xpath_set pom:packaging bundle
%pom_xpath_inject pom:project '<build><sourceDirectory>src</sourceDirectory></build>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
  <extensions>true</extensions>
  <configuration>
    <instructions>
      <Automatic-Module-Name>it.unimi.dsi.fastutil</Automatic-Module-Name>
      <Bundle-Name>it.unimi.dsi.fastutil</Bundle-Name>
      <Bundle-SymbolicName>it.unimi.dsi.fastutil</Bundle-SymbolicName>
      <Export-Package>it.unimi.dsi.fastutil.*</Export-Package>
    </instructions>
  </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE-2.0

%changelog
%autochangelog
