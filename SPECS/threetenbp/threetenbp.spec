# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           threetenbp
Version:        1.7.5
Release:        %autorelease
Summary:        ThreeTen date and time backport for Java
License:        BSD-3-Clause
URL:            https://github.com/ThreeTen/threetenbp
VCS:            git:https://github.com/ThreeTen/threetenbp.git
#!RemoteAsset:  sha256:d48724ad550117d48d2c3edce0f41c690d3ed10480b8398daf71abe7c4c59cd5
Source0:        https://codeload.github.com/ThreeTen/threetenbp/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dmaven.javadoc.skip=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
ThreeTen Backport provides the org.threeten.bp API for applications and
libraries that share date and time types across Java releases.

%prep
%autosetup -n threetenbp-%{version}
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-enforcer-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
