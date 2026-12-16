# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           parboiled
Version:        1.4.1
Release:        %autorelease
Summary:        Parsing expression grammar library for Java
License:        Apache-2.0
URL:            https://github.com/sirthias/parboiled
VCS:            git:https://github.com/sirthias/parboiled.git
#!RemoteAsset:  sha256:5f396cd6f51939efed94f37736440238a86291ed02bcd523aa97aa2eff8de1f2
Source0:        https://codeload.github.com/sirthias/parboiled/tar.gz/refs/tags/%{version}#/parboiled-%{version}.tar.gz
#!RemoteAsset:  sha256:9feae6280b0c0bc2fe7095d222f0f15378f8cf715d8d81f84911bdf7d7e226a5
Source1:        https://maven.aliyun.com/repository/central/org/parboiled/parboiled-core/%{version}/parboiled-core-%{version}.pom
#!RemoteAsset:  sha256:d1ac7f98a8821c9a1bbc76ac3454489a256742ba77e054b7667eafe2a7904ffa
Source2:        https://maven.aliyun.com/repository/central/org/parboiled/parboiled-java/%{version}/parboiled-java-%{version}.pom
Source3:        reactor-pom.xml
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.ow2.asm:asm-util)

%description
Parboiled implements parsing expression grammars. The Java front end
uses ASM to turn grammar rules into parsers.

%prep
%autosetup
cp -p %{SOURCE1} parboiled-core/pom.xml
cp -p %{SOURCE2} parboiled-java/pom.xml
cp -p %{SOURCE3} pom.xml
%pom_xpath_remove "pom:dependency[pom:scope='test']" parboiled-core parboiled-java
%mvn_package :parboiled-reactor __noinstall

%files -f .mfiles
%doc README.markdown
%license LICENSE

%changelog
%autochangelog
