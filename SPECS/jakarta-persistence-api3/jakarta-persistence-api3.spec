# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-persistence-api3
Version:        3.2.0
Release:        %autorelease
Summary:        Jakarta Persistence API for the jakarta.persistence namespace
License:        EPL-2.0 OR BSD-3-Clause
URL:            https://jakarta.ee/specifications/persistence/
VCS:            git:https://github.com/jakartaee/persistence.git
#!RemoteAsset:  sha256:ddb5459be0368d132add899d044fccf9da7802f2dbb54354c5f4a77ee6cfa2fd
Source0:        https://codeload.github.com/jakartaee/persistence/tar.gz/refs/tags/3.2-%{version}-RELEASE#/persistence-3.2-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  api/pom.xml
BuildOption(build):  -DskipSBOM

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
Jakarta Persistence 3 provides mapping annotations, entity management
and query APIs in the jakarta.persistence namespace.

%prep
%autosetup -n persistence-3.2-%{version}-RELEASE
%pom_remove_plugin :maven-enforcer-plugin api
%pom_remove_plugin :maven-javadoc-plugin api

%mvn_compat_version jakarta.persistence:jakarta.persistence-api 3 %{version}

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
