# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           msgpack-java
Version:        0.9.9
Release:        %autorelease
Summary:        MessagePack serialization API for Java
License:        Apache-2.0
URL:            https://github.com/msgpack/msgpack-java
VCS:            git:https://github.com/msgpack/msgpack-java.git
#!RemoteAsset:  sha256:0d12ffc10b26c3fc4c42e1aa4eddf79af617102e62e75aed2e47d153c03ee592
Source0:        https://codeload.github.com/msgpack/msgpack-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:f1d4dafd7353959c99c6b85fa427493363a7bbb9cbf54ae157d26b1430f827e0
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
