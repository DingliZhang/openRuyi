# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           management-api
Version:        3.2.3
Release:        %autorelease
Summary:        GlassFish monitoring and management API
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/orb-gmbal-commons
VCS:            git:https://github.com/eclipse-ee4j/orb-gmbal-commons.git
#!RemoteAsset:  sha256:a11cde6808a10b320e202c7cb0372ff6cbdbdf49c769e8759498a7252c2c6498
Source0:        https://codeload.github.com/eclipse-ee4j/orb-gmbal-commons/tar.gz/refs/tags/%{version}-source#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)

%description
The GlassFish monitoring API provides interfaces and annotations for
publishing counters, range statistics and connection-pool metrics.

%prep
%autosetup -n orb-gmbal-commons-%{version}-source
# The upstream source tag carries the development version in its POM.
%pom_xpath_set pom:project/pom:version %{version}
# Build the Java 8 API without upstream release and publication extensions.
%pom_xpath_remove pom:build
rm src/main/java/module-info.java

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
