# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-servlet
Version:        5.0.0
Release:        %autorelease
Summary:        Jakarta Servlet API
License:        (EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)) AND Apache-2.0
URL:            https://jakarta.ee/specifications/servlet/5.0/
VCS:            git:https://github.com/jakartaee/servlet.git
#!RemoteAsset:  sha256:afb0cd16dce07c45ff3fb4388f9b3f32704e665f2fdbad2f18a8b29fdd46fd43
Source0:        https://codeload.github.com/jakartaee/servlet/tar.gz/refs/tags/%{version}-RELEASE#/servlet-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  api/pom.xml

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)

%description
Jakarta Servlet provides the jakarta.servlet API for handling HTTP
requests and responses in servlet containers.

%prep
%autosetup -n servlet-%{version}-RELEASE
# Retain the EE4J parent and the upstream OSGi manifest and resources.
%pom_remove_plugin :maven-enforcer-plugin api
%pom_remove_plugin :formatter-maven-plugin api
%pom_remove_plugin :impsort-maven-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%pom_remove_plugin :maven-source-plugin api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
