# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           gmbal
Version:        4.0.3
Release:        %autorelease
Summary:        GlassFish management annotations and monitoring API
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/orb-gmbal
VCS:            git:https://github.com/eclipse-ee4j/orb-gmbal.git
#!RemoteAsset:  sha256:843514e85579ae6a594a526945bb64b1fce54e1933eddd347b8a5bf3515c9214
Source0:        https://codeload.github.com/eclipse-ee4j/orb-gmbal/tar.gz/refs/tags/%{version}-RELEASE#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  api-only
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.glassfish.external:management-api)

%description
The GlassFish MBean Annotation Library defines the annotations and
monitoring interfaces used by the Metro web services runtime.

%prep
%autosetup -n orb-gmbal-%{version}-RELEASE
# Metro uses the upstream API-only variant.
%pom_xpath_remove pom:build . api-only
rm api-only/src/main/java/module-info.java

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
