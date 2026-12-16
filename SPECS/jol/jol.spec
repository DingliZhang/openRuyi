# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jol
Version:        0.17
Release:        %autorelease
Summary:        Java object layout analysis library
License:        GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/openjdk/jol
VCS:            git:https://github.com/openjdk/jol.git
#!RemoteAsset:  sha256:447bac4aaf9ebbd451957dcd6873feef23be21616751a39d728f09f34d337443
Source0:        https://codeload.github.com/openjdk/jol/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -am
BuildOption(build):  -pl
BuildOption(build):  :jol-core

BuildRequires:  maven-local

%description
Java Object Layout provides a library for inspecting object headers, field
offsets, JVM layout and memory usage.

%prep
%autosetup
%pom_remove_plugin :maven-source-plugin jol-core
%pom_remove_plugin :maven-javadoc-plugin jol-core
%pom_remove_plugin :maven-license-plugin jol-core
# The legacy PID fallback uses reflection and needs no direct reference
# to the JDK-internal VMManagement interface.
sed -i 's/sun.management.VMManagement management = (sun.management.VMManagement)/Object management =/' \
    jol-core/src/main/java/org/openjdk/jol/vm/sa/ServiceabilityAgentSupport.java

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
