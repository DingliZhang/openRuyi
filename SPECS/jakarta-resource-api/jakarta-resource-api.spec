# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-resource-api
Version:        2.1.0
Release:        %autorelease
Summary:        Jakarta Connectors API
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/jakartaee/connectors
VCS:            git:https://github.com/jakartaee/connectors.git
#!RemoteAsset:  sha256:fe1127dae40bc68794fc295bdd37a0447ae00865974946067d955a489a3e550c
Source0:        https://codeload.github.com/jakartaee/connectors/tar.gz/refs/tags/%{version}-RELEASE#/connectors-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-api)
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api:2)

%description
Jakarta Connectors defines the service contracts that connect application
servers to enterprise information systems.

%prep
%autosetup -n connectors-%{version}-RELEASE
# Build the API separately from the specification, TCK and release tooling.
cp -p api/pom.xml .
mv api/src .
%pom_xpath_remove '/pom:project/pom:build|/pom:project/pom:parent'
%pom_change_dep jakarta.annotation:jakarta.annotation-api ::3
%pom_change_dep jakarta.transaction:jakarta.transaction-api ::2
# EclipseLink still uses the unqualified Java EE coordinate.
%mvn_compat_version jakarta.resource:jakarta.resource-api 2 %{version}

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
