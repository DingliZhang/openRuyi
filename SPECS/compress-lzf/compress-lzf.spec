# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           compress-lzf
Version:        1.1.2
Release:        %autorelease
Summary:        LZF and gzip compression for Java
License:        Apache-2.0
URL:            https://github.com/ning/compress
VCS:            git:https://github.com/ning/compress.git
#!RemoteAsset:  sha256:df9a466f871fcd87d684e451e2119e1e4374d0baa136082ee4bafb2c22457c47
Source0:        https://codeload.github.com/ning/compress/tar.gz/refs/tags/compress-lzf-%{version}#/compress-lzf-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -Dmaven.compiler.source=8
BuildOption(build):  -Dmaven.compiler.target=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml:oss-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
The Java LZF library encodes and decodes LZF streams and implements
parallel compression and block-oriented stream processing.

%prep
%autosetup -n compress-compress-lzf-%{version}

%pom_remove_plugin :moditect-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
