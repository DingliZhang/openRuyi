# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           glassfish-pfl
Version:        5.1.1
Release:        %autorelease
Summary:        Eclipse ORB Primitive Function Library
License:        BSD-3-Clause AND (EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/eclipse-ee4j/orb-gmbal-pfl
VCS:            git:https://github.com/eclipse-ee4j/orb-gmbal-pfl.git
#!RemoteAsset:  sha256:4cd24013035eb3fb89f566dad972cccea937b47f44bf91dc4a35425e061bbc0c
Source0:        https://codeload.github.com/eclipse-ee4j/orb-gmbal-pfl/tar.gz/refs/tags/%{version}#/orb-gmbal-pfl-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.ow2.asm:asm-util)

%description
The Eclipse ORB Primitive Function Library provides bytecode generation,
tracing, timers and related tools for the GlassFish management library.

%prep
%autosetup -n orb-gmbal-pfl-%{version}
%pom_disable_module pfl-test
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-gpg-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-scm-publish-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
