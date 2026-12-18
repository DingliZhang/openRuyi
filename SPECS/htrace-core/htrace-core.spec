# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           htrace-core
Version:        3.1.0
Release:        %autorelease
Summary:        Tracing API and instrumentation for distributed Java applications
License:        Apache-2.0
URL:            https://attic.apache.org/projects/htrace.html
VCS:            git:https://github.com/apache/incubator-retired-htrace.git
#!RemoteAsset:  sha256:302d5dd89e6bc96811d93639bad370f1cb6e5ac5c11d99fe697201226f1b24a1
Source0:        https://codeload.github.com/apache/incubator-retired-htrace/tar.gz/refs/tags/%{version}#/htrace-core-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -pl
BuildOption(build):  :htrace,:htrace-core

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache:apache:pom:14)

%description
Apache HTrace records the timing and parentage of operations that cross
process boundaries. This package supplies the Java library used by
Accumulo to create spans and pass them through RPC calls.

%prep
%autosetup -n incubator-retired-htrace-%{version}

# The Java API is independent of the Go daemon and optional storage backends.
%pom_xpath_set pom:parent/pom:version 14
%pom_remove_plugin :maven-antrun-plugin htrace-core
%pom_remove_plugin -r :maven-assembly-plugin
%pom_remove_plugin :maven-source-plugin . htrace-core
%pom_remove_plugin :maven-javadoc-plugin . htrace-core
%pom_remove_plugin :maven-gpg-plugin . htrace-core
%pom_remove_plugin :apache-rat-plugin . htrace-core
# Keep the distribution Jackson and logging libraries on the class path.
%pom_remove_plugin :maven-shade-plugin . htrace-core
%pom_xpath_set pom:configuration/pom:source 8
%pom_xpath_set pom:configuration/pom:target 8

%files -f .mfiles
%doc README.md DISCLAIMER.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
