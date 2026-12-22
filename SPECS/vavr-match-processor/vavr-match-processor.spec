# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vavr-match-processor
Version:        1.0.0
Release:        %autorelease
Summary:        Annotation processor for Vavr patterns
License:        Apache-2.0
URL:            https://github.com/vavr-io/vavr-match-processor
VCS:            git:https://github.com/vavr-io/vavr-match-processor.git
#!RemoteAsset:  sha256:90a55734e6a86321315b0e3b4b2faee82d0157c01b3dfcf01ef06f38f5b3a9a8
Source0:        https://codeload.github.com/vavr-io/vavr-match-processor/tar.gz/refs/tags/v%{version}#/vavr-match-processor-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.vavr:vavr-match)

%description
The Vavr Match processor generates type-safe pattern classes from methods
annotated with Unapply.

%prep
%autosetup -n vavr-match-processor-%{version}
# Use the distribution compiler and archive plugins.
%pom_xpath_remove /pom:project/pom:build

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
