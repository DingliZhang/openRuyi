# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           jakarta-json
Version:        2.1.3
Release:        %autorelease
Summary:        Jakarta JSON Processing API
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://jakarta.ee/specifications/jsonp/
VCS:            git:https://github.com/jakartaee/jsonp-api.git
#!RemoteAsset:  sha256:db146741c185c54802275e0087d7cf3803b8a2c6ff2ea2d7fcce4f3a514801f7
Source0:        https://codeload.github.com/jakartaee/jsonp-api/tar.gz/refs/tags/%{version}-RELEASE#/jsonp-api-%{version}-RELEASE.tar.gz
BuildArch:      noarch


# The compiler plugin needs JavaParser before Maven can build itself.
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
%endif
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
Jakarta JSON Processing provides object model and streaming APIs for
parsing, generating, transforming and querying JSON documents.

%prep
%autosetup -n jsonp-api-%{version}-RELEASE
# Supply the release tag's commit in the manifest without invoking Git.
%pom_remove_plugin :buildnumber-maven-plugin api
%pom_remove_plugin :glassfish-copyright-maven-plugin api
%pom_remove_plugin :maven-source-plugin api

%build
%mvn_build -j -- -f api/pom.xml -DbuildNumber=b7f9d851b854686ccbc1495ad8c71615265f6b71

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
