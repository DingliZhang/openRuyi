# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-cdi-2
Version:        2.0.2
Release:        %autorelease
Summary:        Contexts and Dependency Injection API for javax.enterprise
License:        Apache-2.0
URL:            https://jakarta.ee/specifications/cdi/
VCS:            git:https://github.com/jakartaee/cdi.git
#!RemoteAsset:  sha256:0b912cfe45ec4e3ff00c98ea6eaa9bd7523c8c903788e64b8b991467b885620d
Source0:        https://codeload.github.com/jakartaee/cdi/tar.gz/refs/tags/%{version}#/cdi-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  api/pom.xml
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.el:jakarta.el-api:3)
BuildRequires:  mvn(jakarta.interceptor:jakarta.interceptor-api:1)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)

%description
CDI 2 provides the javax.enterprise API used by Java EE applications.

%prep
%autosetup -n cdi-%{version}
# CDI 2 retains the javax namespace in the Jakarta EE 8 coordinates.
%pom_change_dep jakarta.inject:jakarta.inject-api javax.inject:javax.inject:any api
%pom_change_dep jakarta.el:jakarta.el-api jakarta.el:jakarta.el-api:3 api
%pom_change_dep jakarta.interceptor:jakarta.interceptor-api jakarta.interceptor:jakarta.interceptor-api:1 api
%pom_remove_plugin :maven-javadoc-plugin api
%mvn_compat_version jakarta.enterprise:jakarta.enterprise.cdi-api 2
%mvn_alias jakarta.enterprise:jakarta.enterprise.cdi-api javax.enterprise:cdi-api

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
