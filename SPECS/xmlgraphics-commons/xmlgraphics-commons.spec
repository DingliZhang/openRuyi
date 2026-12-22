# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           xmlgraphics-commons
Version:        2.12
Release:        %autorelease
Summary:        Shared graphics library for Apache Batik and FOP
License:        Apache-2.0
URL:            https://xmlgraphics.apache.org/commons/
VCS:            git:https://github.com/apache/xmlgraphics-commons.git
#!RemoteAsset:  sha256:5d6e8ead658006746769a44ac6f0f8744cda1610a1573be037da6eb84c308f29
Source0:        https://archive.apache.org/dist/xmlgraphics/commons/source/xmlgraphics-commons-%{version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-logging:commons-logging)

%description
XML Graphics Commons provides image loading, graphics and font utilities
shared by the Batik SVG toolkit and the FOP document formatter.

%patchlist
# Keep ICC stream alignment compatible with the system Commons IO API.
2000-use-ranged-write-for-icc-padding.patch

%prep
%autosetup -p1
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_xpath_remove "/pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId!='maven-jar-plugin']|/pom:project/pom:profiles"

%files -f .mfiles
%doc README
%license LICENSE NOTICE

%changelog
%autochangelog
