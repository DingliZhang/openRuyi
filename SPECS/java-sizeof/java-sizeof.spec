# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-sizeof
Version:        0.0.5
Release:        %autorelease
Summary:        Java object size estimator
License:        Apache-2.0
URL:            https://github.com/dweiss/java-sizeof
VCS:            git:https://github.com/dweiss/java-sizeof.git
#!RemoteAsset:  sha256:2cd494ecfb93957d9cba92aa00d2eb90d6dac53f6cfd6bc02b69748a0fb228c1
Source0:        https://codeload.github.com/dweiss/java-sizeof/tar.gz/refs/tags/release/%{version}#/java-sizeof-%{version}.tar.gz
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
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)

%description
This library estimates the memory occupied by Java objects and arrays.
It supports shallow and recursive estimates without a Java agent.

%prep
%autosetup -n java-sizeof-release-%{version}

%files -f .mfiles
%doc README.txt
%license java-sizeof.LICENSE java-sizeof.NOTICE

%changelog
%autochangelog
