# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           okio
Version:        1.17.6
Release:        %autorelease
Summary:        Byte and character I/O library for Java
License:        Apache-2.0
URL:            https://github.com/square/okio
VCS:            git:https://github.com/square/okio.git
#!RemoteAsset:  sha256:a2dc5afe3c511753ecfe33a042046e59d7c7c00a1d43e4d26ee30d7ae5f82f31
Source0:        https://codeload.github.com/square/okio/tar.gz/refs/tags/okio-parent-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Okio offers buffered sources, sinks and immutable byte strings for Java
streams, files, sockets and HTTP clients.

%prep
%autosetup -n okio-okio-parent-%{version}
%pom_disable_module benchmarks
%pom_disable_module samples
# Use the system javac and omit upstream release checks.
%pom_remove_plugin :maven-compiler-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :animal-sniffer-maven-plugin okio

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
