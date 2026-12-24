# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The 2.2.0-RELEASE tag follows the update to 2.2.1-SNAPSHOT. Use the
# upstream release commit with the matching API POM.
%global commit  cc3fa9676617c90ae88c403622223f6d1b8225f4

Name:           jakarta-interceptors
Version:        2.2.0
Release:        %autorelease
Summary:        Jakarta Interceptors API
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://jakarta.ee/specifications/interceptors/
VCS:            git:https://github.com/jakartaee/interceptors.git
#!RemoteAsset:  sha256:b6da4a037eee70e0bf3a10a37312604605c37e891eec7ae865cfc5d1d0d4f8ff
Source0:        https://codeload.github.com/jakartaee/interceptors/tar.gz/%{commit}#/interceptors-%{commit}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
Jakarta Interceptors defines the annotations and invocation context used
to intercept method calls, constructors and lifecycle events.

%prep
%autosetup -n interceptors-%{commit}
%pom_disable_module spec
%pom_remove_plugin :maven-enforcer-plugin . api
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%mvn_package :interceptor-api-parent __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
