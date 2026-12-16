# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           failsafe-2
Version:        2.4.4
Release:        %autorelease
Summary:        Failsafe 2 fault tolerance policies for Java
License:        Apache-2.0
URL:            https://failsafe.dev/
VCS:            git:https://github.com/failsafe-lib/failsafe.git
#!RemoteAsset:  sha256:36c03aac4a0998ce245eb34d81294ce1c648e920e9918ff437b4bcf410a3c7e2
Source0:        https://codeload.github.com/failsafe-lib/failsafe/tar.gz/refs/tags/failsafe-%{version}#/failsafe-failsafe-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
The net.jodah API provides retry, timeout, circuit breaker and fallback policies
for synchronous and asynchronous operations in Java.

%prep
%autosetup -n failsafe-failsafe-%{version}
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :coveralls-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
