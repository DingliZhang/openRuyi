# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-interceptors-1
Version:        1.2.5
Release:        %autorelease
Summary:        Interceptors API for the javax namespace
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://jakarta.ee/specifications/interceptors/
VCS:            git:https://github.com/jakartaee/interceptors.git
#!RemoteAsset:  sha256:d014fef7546d32f8a864f5c149bd8c55b57e078c8eb6a73c642edc74258df305
Source0:        https://codeload.github.com/jakartaee/interceptors/tar.gz/refs/tags/%{version}-RELEASE#/interceptors-%{version}-RELEASE.tar.gz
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
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
The Interceptors API for applications using javax.interceptor.

%prep
%autosetup -n interceptors-%{version}-RELEASE
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:source' 8 api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:target' 8 api
# The EJB Timer class appears only in the InvocationContext Javadoc.
%pom_remove_dep jakarta.ejb:jakarta.ejb-api api
%mvn_compat_version jakarta.interceptor:jakarta.interceptor-api 1
%mvn_alias jakarta.interceptor:jakarta.interceptor-api javax.interceptor:javax.interceptor-api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
