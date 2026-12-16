# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 9.9.0-scala-1

Name:           scala-asm
Version:        9.9.0.scala.1
Release:        %autorelease
Summary:        ASM bytecode library for the Scala compiler
License:        BSD-3-Clause
URL:            https://github.com/scala/scala-asm
VCS:            git:https://github.com/scala/scala-asm.git
#!RemoteAsset:  sha256:58b09df692a888634eb0c174e656adc3d4ecddc42f8cb6076b2b114fe9b12576
Source0:        https://codeload.github.com/scala/scala-asm/tar.gz/refs/tags/v%{upstream_version}#/%{name}-v%{upstream_version}.tar.gz
# The project publishes its Maven metadata from build.sbt.
#!RemoteAsset:  sha256:959b6da9867fbf2e687976ad572052fee22c1dbb3da95fcb16228d05544dfdc1
Source1:        https://maven.aliyun.com/repository/central/org/scala-lang/modules/%{name}/%{upstream_version}/%{name}-%{upstream_version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dmaven.compiler.parameters=true

BuildRequires:  maven-local

%description
The Scala compiler uses this fork of ASM to read and generate JVM bytecode.
It provides the scala.tools.asm packages independently of org.objectweb.asm.

%prep
%autosetup -n %{name}-%{upstream_version}
cp -p %{SOURCE1} pom.xml

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
