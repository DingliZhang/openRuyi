# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Guice 6 needs this API before Maven is available.
%bcond bootstrap 1

Name:           jakarta-inject
Version:        2.0.1
Release:        %autorelease
Summary:        Jakarta Dependency Injection API
License:        Apache-2.0
URL:            https://jakarta.ee/specifications/dependency-injection/
VCS:            git:https://github.com/jakartaee/inject.git
#!RemoteAsset:  sha256:51df7e4b118f67f37eb55128dfe475a55b702581609987b06908d744bc5ee33c
Source0:        https://codeload.github.com/jakartaee/inject/tar.gz/refs/tags/%{version}#/inject-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
%endif

%description
Jakarta Dependency Injection supplies the jakarta.inject annotations and
Provider interface used by dependency injection frameworks.

%prep
%autosetup -n inject-%{version}
%if %{with bootstrap}
%pom_remove_parent
%endif
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.md

%changelog
%autochangelog
