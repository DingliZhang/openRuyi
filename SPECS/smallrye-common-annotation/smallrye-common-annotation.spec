# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           smallrye-common-annotation
Version:        2.22.2
Release:        %autorelease
Summary:        Shared annotations for SmallRye libraries
License:        Apache-2.0
URL:            https://github.com/smallrye/smallrye-common
VCS:            git:https://github.com/smallrye/smallrye-common.git
#!RemoteAsset:  sha256:0c6cffeebd1b5cc0ed443057e46814a309c4242f43e2469a8c96c656744b73d4
Source0:        https://codeload.github.com/smallrye/smallrye-common/tar.gz/refs/tags/%{version}#/smallrye-common-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-api)

%description
These annotations describe threading, API status and injection points
shared by SmallRye components.

%prep
%autosetup -n smallrye-common-%{version}
cp -p annotation/pom.xml .
mv annotation/src .
%pom_xpath_remove '/pom:project/pom:parent|/pom:project/pom:build'
%pom_xpath_inject pom:project '<groupId>io.smallrye.common</groupId><version>%{version}</version>'
%pom_change_dep jakarta.enterprise:jakarta.enterprise.cdi-api ::any

%files -f .mfiles
%doc README.adoc
%license LICENSE

%changelog
%autochangelog
