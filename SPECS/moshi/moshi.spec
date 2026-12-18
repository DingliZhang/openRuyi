# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           moshi
Version:        1.8.0
Release:        %autorelease
Summary:        Streaming JSON reader, writer and adapters for Java
License:        Apache-2.0
URL:            https://github.com/square/moshi
VCS:            git:https://github.com/square/moshi.git
#!RemoteAsset:  sha256:6d1730508fb6a87c6314356326f172e9688d51250e1915db32dbf1bd6e76966c
Source0:        https://codeload.github.com/square/moshi/tar.gz/refs/tags/moshi-parent-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.squareup.okio:okio)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)

%description
Moshi maps JSON data to Java objects and provides streaming JSON
readers, writers and adapters for common value types.

%prep
%autosetup -n %{name}-%{name}-parent-%{version}
# The core and adapters are the Java modules of the Moshi release.
%pom_xpath_remove "pom:modules/pom:module[.!='moshi' and .!='adapters']"
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-compiler-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :maven-javadoc-plugin moshi

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
