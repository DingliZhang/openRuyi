# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jnr-a64asm
Version:        1.0.0
Release:        %autorelease
Summary:        AArch64 assembler for the Java Native Runtime
License:        Apache-2.0
URL:            https://github.com/jnr/jnr-a64asm
VCS:            git:https://github.com/jnr/jnr-a64asm.git
#!RemoteAsset:  sha256:bd004860ca2d2df325fe96b6e614fecf4a5528209741db7dcfa5f391b3a2f9a4
Source0:        https://codeload.github.com/jnr/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JNR uses this Java library to encode AArch64 instructions for native calls.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
