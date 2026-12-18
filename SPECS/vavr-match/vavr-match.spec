# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vavr-match
Version:        1.0.0
Release:        %autorelease
Summary:        Annotations for pattern matching with Vavr
License:        Apache-2.0
URL:            https://github.com/vavr-io/vavr-match
VCS:            git:https://github.com/vavr-io/vavr-match.git
#!RemoteAsset:  sha256:cfd6c793d5043321888def1af7d6b86ae76945dfb1d7798d2a0a3fd47ab7a4cd
Source0:        https://codeload.github.com/vavr-io/vavr-match/tar.gz/refs/tags/v%{version}#/vavr-match-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
The Patterns and Unapply annotations describe a type and the methods used
to extract its components.

%prep
%autosetup -n vavr-match-%{version}
# Use the distribution compiler and archive plugins.
%pom_xpath_remove /pom:project/pom:build

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
