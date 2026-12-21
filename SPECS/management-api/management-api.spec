# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           management-api
Version:        3.3.0
Release:        %autorelease
Summary:        GlassFish monitoring and management API
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/orb-gmbal-commons
VCS:            git:https://github.com/eclipse-ee4j/orb-gmbal-commons.git
#!RemoteAsset:  sha256:afeb2200d2231e7d79372a3a7ed5b0d84ef2db2e2c71c81a288589afa3034405
Source0:        https://codeload.github.com/eclipse-ee4j/orb-gmbal-commons/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)

%description
The GlassFish monitoring API provides interfaces and annotations for
publishing counters, range statistics and connection-pool metrics.

%prep
%autosetup -n orb-gmbal-commons-%{version}
%pom_xpath_remove pom:build

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
