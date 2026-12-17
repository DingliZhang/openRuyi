# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           staxmate
Version:        2.4.2
Release:        %autorelease
Summary:        Streaming XML reader and writer helpers for StAX
License:        BSD-3-Clause
URL:            https://github.com/FasterXML/StaxMate
VCS:            git:https://github.com/FasterXML/StaxMate.git
#!RemoteAsset:  sha256:5e0686cd2a74ba2e28dc74bcbe0f6b04461c5bef748ff1dfd60aa10f3d89f22b
Source0:        https://codeload.github.com/FasterXML/StaxMate/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml:oss-parent:pom:)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)

%description
StaxMate provides a cursor API for reading XML with StAX and helpers
for producing well-formed XML using the StAX2 writer interface.

%prep
%autosetup -n StaxMate-%{name}-%{version}
# JDK 25 can compile the Java 8 API level and newer.
%pom_xpath_set 'pom:properties/*[starts-with(local-name(), "javac.") or starts-with(local-name(), "maven.compiler.")][text()="1.6"]' 8
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
