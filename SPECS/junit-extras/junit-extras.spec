# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           junit-extras
Version:        0.3
Release:        %autorelease
Summary:        Additional JUnit assertions for Java utility classes
License:        Apache-2.0
URL:            https://github.com/davidmoten/junit-extras
#!RemoteAsset:  sha256:65f05267cbd3f13120a16833baee42aec8359103d47d3733200515487eab37e3
Source0:        https://codeload.github.com/davidmoten/junit-extras/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)

%description
JUnit Extras provides assertions for testing the structure and visibility
of utility classes.

%prep
%autosetup
%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>com.github.davidmoten</groupId>'
%pom_remove_plugin :maven-site-plugin

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
