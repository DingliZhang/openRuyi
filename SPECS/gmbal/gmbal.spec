# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           gmbal
Version:        4.1.2
Release:        %autorelease
Summary:        GlassFish management annotations and monitoring API
License:        BSD-3-Clause AND (EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/eclipse-ee4j/orb-gmbal
VCS:            git:https://github.com/eclipse-ee4j/orb-gmbal.git
#!RemoteAsset:  sha256:e1c6aa4af396f6c4c07f9bc7b61cb5cbb5bba5e1039476c28f1948a689cea499
Source0:        https://codeload.github.com/eclipse-ee4j/orb-gmbal/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.external:management-api)
BuildRequires:  mvn(org.glassfish.pfl:pfl-basic)
BuildRequires:  mvn(org.glassfish.pfl:pfl-basic-tools)
BuildRequires:  mvn(org.glassfish.pfl:pfl-tf)
BuildRequires:  mvn(org.glassfish.pfl:pfl-tf-tools)

%description
The GlassFish MBean Annotation Library defines the annotations and
monitoring interfaces used by the Metro web services runtime.

%prep
%autosetup -n orb-gmbal-%{version}
# Build the API and its implementation as distinct Java modules. The
# distribution handles the upstream license files in the RPM.
%pom_xpath_remove pom:build . api-only impl

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
