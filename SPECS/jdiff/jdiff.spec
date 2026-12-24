# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit d667ecde9f97d345950679af3ae9dad46e1d9e82

Name:           jdiff
Version:        1.1.2
Release:        %autorelease
Summary:        Javadoc doclet for comparing two versions of a Java API
License:        LGPL-2.1-only
URL:            https://github.com/zhtttylz/jdiff
VCS:            git:https://github.com/zhtttylz/jdiff.git
#!RemoteAsset:  sha256:27be59da155fcbacdaec17cdaf58ee036a8d3ba8ee4169d5427a3e780f26e9ff
Source0:        https://codeload.github.com/zhtttylz/jdiff/tar.gz/%{commit}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.ant:ant)

%description
JDiff compares public APIs and generates reports of source and binary
compatibility changes. This version implements the JDK 17 doclet API used
by the Apache Hadoop API documentation tools.

%prep
%autosetup -n jdiff-%{commit}
# Do not use the legacy doclet and Xerces binaries supplied with Ant.
rm -f lib/*.jar
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin

%files -f .mfiles
%doc README.txt
%license LICENSE.txt

%changelog
%autochangelog
