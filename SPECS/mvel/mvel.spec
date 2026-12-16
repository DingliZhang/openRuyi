# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           mvel
Version:        2.6.0.Final
Release:        %autorelease
Summary:        Expression language and template engine for Java
License:        Apache-2.0
URL:            https://github.com/mvel/mvel
VCS:            git:https://github.com/mvel/mvel.git
#!RemoteAsset:  sha256:4c6a66c0e52632cb4602dd31bdf41dec2dbadd67956e14ec39cc79367f559f48
Source0:        https://codeload.github.com/mvel/mvel/tar.gz/refs/tags/mvel2-%{version}#/mvel-mvel2-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
MVEL compiles expressions and renders text templates using Java objects.
It includes an interactive shell that can run template generation scripts.

%prep
%autosetup -n mvel-mvel2-%{version}
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
# Use the distribution ASM library instead of relocating a copy.
%pom_remove_plugin :maven-shade-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
