# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jzlib
Version:        1.1.5
Release:        %autorelease
Summary:        Java implementation of zlib
License:        BSD-3-Clause
URL:            https://github.com/jruby/jzlib
VCS:            git:https://github.com/jruby/jzlib.git
#!RemoteAsset:  sha256:ccfc2a112509260305c8f0c57c6150ba117ff3eea5805b1d5b0d2369fbb37dd5
Source0:        https://codeload.github.com/jruby/jzlib/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JZlib implements the zlib interface for Java, including support for raw
DEFLATE, zlib and gzip streams.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_plugin :maven-compiler-plugin
# JRuby adds GZIPInputStream.getModifiedTime() to the original JCraft API.
# Netty still refers to the original Maven coordinate.
%mvn_alias org.jruby:jzlib com.jcraft:jzlib

%files -f .mfiles
%doc README ChangeLog
%license LICENSE.txt

%changelog
%autochangelog
