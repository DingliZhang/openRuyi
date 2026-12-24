# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-persistence-api-2
Version:        2.2.3
Release:        %autorelease
Summary:        Jakarta Persistence API for the javax.persistence namespace
License:        EPL-2.0 OR BSD-3-Clause
URL:            https://jakarta.ee/specifications/persistence/
VCS:            git:https://github.com/jakartaee/persistence.git
#!RemoteAsset:  sha256:52acb90ba08da87264dccac55bde62fb55f020eeab99200379b42d345a904f9a
Source0:        https://codeload.github.com/jakartaee/persistence/tar.gz/refs/tags/2.2-%{version}-RELEASE#/persistence-2.2-%{version}-RELEASE.tar.gz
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
Jakarta Persistence 2.2 provides the javax.persistence annotations and
interfaces for mapping Java objects to a relational database.

%prep
%autosetup -n persistence-2.2-%{version}-RELEASE
%pom_remove_plugin :maven-enforcer-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
# The tag stores the legal files at the root of the repository.
%pom_xpath_set pom:legal.doc.source '${project.basedir}/..' api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
