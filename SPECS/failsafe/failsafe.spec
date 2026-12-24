# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           failsafe
Version:        3.3.2
Release:        %autorelease
Summary:        Fault tolerance policies for Java
License:        Apache-2.0
URL:            https://github.com/failsafe-lib/failsafe
VCS:            git:https://github.com/failsafe-lib/failsafe.git
#!RemoteAsset:  sha256:3ca1ffb5500131d994c085367bccf07ba6790f1975ea9b7d88ca065cd20c6758
Source0:        https://codeload.github.com/failsafe-lib/failsafe/tar.gz/refs/tags/failsafe-parent-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  .,core

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Failsafe provides retry, timeout, circuit breaker and fallback policies
for synchronous and asynchronous operations using the dev.failsafe API.

%prep
%autosetup -n failsafe-failsafe-parent-%{version}
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :coveralls-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :moditect-maven-plugin core

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
