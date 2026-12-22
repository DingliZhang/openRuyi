# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           msgpack-java
Version:        0.9.12
Release:        %autorelease
Summary:        MessagePack serialization API for Java
License:        Apache-2.0
URL:            https://github.com/msgpack/msgpack-java
VCS:            git:https://github.com/msgpack/msgpack-java.git
#!RemoteAsset:  sha256:261c85763eab999645bf5dcd30b180f0c36b31482a9df28d782a191a935bdeb9
Source0:        https://codeload.github.com/msgpack/msgpack-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:40ecb7cf1849100d76595c407335e37f518a2c5d4cc1e8b9b36282f395c5ed1d
Source1:        https://maven.aliyun.com/repository/central/org/msgpack/msgpack-core/%{version}/msgpack-core-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.source=8
BuildOption(build):  -Dmaven.compiler.target=8

BuildRequires:  maven-local

%description
The MessagePack core library encodes and decodes binary messages and
provides streaming readers and writers for Java applications.

%prep
%autosetup
# The SBT build publishes the Maven descriptor for msgpack-core.
cp -p %{SOURCE1} pom.xml
mv msgpack-core/src .

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE

%changelog
%autochangelog
