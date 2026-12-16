# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jamm
Version:        0.4.0
Release:        %autorelease
Summary:        Java agent for memory measurements
License:        Apache-2.0
URL:            https://github.com/jbellis/jamm
VCS:            git:https://github.com/jbellis/jamm.git
#!RemoteAsset:  sha256:5ad06373166c92dd578c34bceb53b4a3ab983040c7f463671d574f3631e26b4b
Source0:        https://codeload.github.com/jbellis/jamm/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  maven-local

%description
Jamm measures the memory used by Java objects, including their object
graphs. It supports instrumentation through a Java agent.

%prep
%autosetup
# The benchmark goal runs only on test sources.
# JDK-specific test executions perform toolchain selection even when tests are skipped.
%pom_remove_plugin :maven-surefire-plugin
%pom_remove_plugin :jmh-maven-plugin

%files -f .mfiles
%doc README.md
%license license.txt

%changelog
%autochangelog
