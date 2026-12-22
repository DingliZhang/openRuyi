# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jmh
Version:        1.37
Release:        %autorelease
Summary:        OpenJDK Java Microbenchmark Harness
License:        GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/openjdk/jmh
VCS:            git:https://github.com/openjdk/jmh.git
#!RemoteAsset:  sha256:d6bc79d4b49c975573f7771c92e2b8ce93117e695a8b937bc9ab70f5d8c14867
Source0:        https://codeload.github.com/openjdk/jmh/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(net.sf.jopt-simple:jopt-simple)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
JMH provides the benchmark harness, annotation processor and bytecode
generators used to build and run Java microbenchmarks.

%prep
%autosetup
# SSH support is used for site publication only.
%pom_xpath_remove pom:build/pom:extensions jmh-core
# Limit the harness build to the library and generators.
%pom_disable_module jmh-core-it
%pom_disable_module jmh-core-ct
%pom_disable_module jmh-core-benchmarks
%pom_disable_module jmh-samples
%pom_disable_module jmh-archetypes
%pom_remove_plugin -r :maven-license-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE THIRD-PARTY

%changelog
%autochangelog
