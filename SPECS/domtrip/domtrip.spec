# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           domtrip
Version:        1.9.0
Release:        %autorelease
Summary:        Round-trip XML editing for Java and Maven
License:        EPL-2.0
URL:            https://github.com/maveniverse/domtrip
VCS:            git:https://github.com/maveniverse/domtrip.git
#!RemoteAsset:  sha256:0aa40fa5d07a40fa67d66214746540084e4dbe0569f49aac01edd82a5c4dd341
Source0:        https://codeload.github.com/maveniverse/domtrip/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildRequires:  maven-local
BuildRequires:  mvn(jaxen:jaxen)

%description
DomTrip edits XML documents while preserving whitespace, comments and
attribute order. It includes Maven POM editing helpers and a Jaxen adapter.

%prep
%autosetup
# Nisse derives the release number from Git metadata missing in the archive.
rm -f .mvn/extensions.xml .mvn/maven.config
sed -i 's/${nisse.jgit.dynamicVersion}/%{version}/g' pom.xml {core,jaxen,maven}/pom.xml
%pom_remove_parent
%pom_disable_module website
%pom_remove_plugin :maven-javadoc-plugin core jaxen maven

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
