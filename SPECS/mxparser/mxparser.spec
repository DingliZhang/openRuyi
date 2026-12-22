# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           mxparser
Version:        1.2.3
Release:        %autorelease
Summary:        Streaming XML parser implementing the XML Pull API
License:        xpp
URL:            https://github.com/x-stream/mxparser
VCS:            git:https://github.com/x-stream/mxparser.git
#!RemoteAsset:  sha256:65ff0685a991ee8c1ffe36da0afdf767e607b20cccdf36825b1231751b80dfc0
Source0:        https://codeload.github.com/x-stream/mxparser/tar.gz/refs/tags/v-%{version}#/mxparser-v-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(xmlpull:xmlpull)

%description
MXParser is a streaming XML pull parser maintained by the XStream
project. It implements the standard XmlPullParser interface.

%prep
%autosetup -n mxparser-v-%{version}
%pom_xpath_remove '/pom:project/pom:build|/pom:project/pom:profiles'
%pom_remove_dep junit:junit

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
