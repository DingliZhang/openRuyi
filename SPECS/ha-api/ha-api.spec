# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ha-api
Version:        3.1.13
Release:        %autorelease
Summary:        High availability interfaces for GlassFish
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/eclipse-ee4j/glassfish-ha-api
VCS:            git:https://github.com/eclipse-ee4j/glassfish-ha-api.git
#!RemoteAsset:  sha256:e36d52262c7e84e40e53540d195523f15e2f6bbfdada7ad355488601c7c2f687
Source0:        https://codeload.github.com/eclipse-ee4j/glassfish-ha-api/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.glassfish.hk2:hk2-api)

%description
The GlassFish HA API provides a common backing store abstraction for
distributing application state and accessing high availability services.

%prep
%autosetup -n glassfish-ha-api-%{version}
%pom_xpath_set pom:project/pom:version %{version}
# Only org.jvnet.hk2.annotations.Contract is required from the HK2 aggregate.
%pom_change_dep org.glassfish.hk2:hk2 org.glassfish.hk2:hk2-api:any
%pom_xpath_remove pom:build
rm src/main/java/module-info.java

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
