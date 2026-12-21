# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ha-api
Version:        3.2.0
Release:        %autorelease
Summary:        High availability interfaces for GlassFish
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/eclipse-ee4j/glassfish-ha-api
VCS:            git:https://github.com/eclipse-ee4j/glassfish-ha-api.git
#!RemoteAsset:  sha256:05d53269e36929579062a0e500f0decf5fa316d44e7f10fbb2aef54e431a10cf
Source0:        https://codeload.github.com/eclipse-ee4j/glassfish-ha-api/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.hk2:hk2-api)

%description
The GlassFish HA API provides a common backing store abstraction for
distributing application state and accessing high availability services.

%prep
%autosetup -n glassfish-ha-api-%{version}
# Only org.jvnet.hk2.annotations.Contract is required from the HK2 aggregate.
%pom_change_dep org.glassfish.hk2:hk2 org.glassfish.hk2:hk2-api:any
%pom_xpath_remove pom:build
rm src/main/java/module-info.java

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
