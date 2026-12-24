# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-websocket
Version:        2.2.0
Release:        %autorelease
Summary:        Jakarta WebSocket client and server APIs
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/jakartaee/websocket
VCS:            git:https://github.com/jakartaee/websocket.git
#!RemoteAsset:  sha256:e8a79a28618109784446140388e705ac1304fd9981e61450b2e0fc0cfb6321be
Source0:        https://codeload.github.com/jakartaee/websocket/tar.gz/refs/tags/%{version}-RELEASE#/websocket-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -f
BuildOption(build):  api/pom.xml

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
Jakarta WebSocket provides the interfaces for applications that use
WebSocket endpoints on clients and servers.

%prep
%autosetup -n websocket-%{version}-RELEASE
%pom_xpath_remove '/pom:project/pom:build|/pom:project/pom:parent' api
%pom_xpath_remove '/pom:project/pom:build' api/client api/server

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
