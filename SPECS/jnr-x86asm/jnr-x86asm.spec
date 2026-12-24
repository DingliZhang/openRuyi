# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jnr-x86asm
Version:        1.0.2
Release:        %autorelease
Summary:        Assembler for the Java Native Runtime on x86
License:        MIT
URL:            https://github.com/jnr/jnr-x86asm
VCS:            git:https://github.com/jnr/jnr-x86asm.git
#!RemoteAsset:  sha256:c5f2b543695241c9549bf84151cb37b0c09335f442a36dbdae494e9a35a68f73
Source0:        https://codeload.github.com/jnr/%{name}/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JNR uses this Java library to encode x86 and x86-64 instructions for
native calls.

%prep
%autosetup

%files -f .mfiles
%doc README
%license LICENSE

%changelog
%autochangelog
