# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jzlib
Version:        1.1.3
Release:        %autorelease
Summary:        Java implementation of zlib
License:        BSD-3-Clause
URL:            https://www.jcraft.com/jzlib/
VCS:            git:https://github.com/ymnk/jzlib.git
#!RemoteAsset:  sha256:83da656205fe9cae8fc17aaff71237836acac582a88116c7579e362126bd0ec4
Source0:        https://codeload.github.com/ymnk/jzlib/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local

%description
JZlib implements the zlib interface for Java, including support for raw
DEFLATE, zlib and gzip streams.

%prep
%autosetup
%pom_remove_plugin :maven-compiler-plugin

%files -f .mfiles
%doc README ChangeLog
%license LICENSE.txt

%changelog
%autochangelog
