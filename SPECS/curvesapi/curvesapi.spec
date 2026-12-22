# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           curvesapi
Version:        1.08
Release:        %autorelease
Summary:        Java library for parameterized curves
License:        BSD-3-Clause
URL:            https://github.com/virtuald/curvesapi
VCS:            git:https://github.com/virtuald/curvesapi.git
#!RemoteAsset:  sha256:6bf0db30ae5a66e34e4df0aee1b616e9149bc6f57c05d74f9210d0e41e8ab82c
Source0:        https://codeload.github.com/virtuald/curvesapi/tar.gz/refs/tags/%{version}#/curvesapi-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
CurvesAPI supplies implementations of spline and Bezier curves and
tools to flatten them into piecewise linear paths.

%prep
%autosetup -n curvesapi-%{version}
%pom_xpath_remove "/pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId!='maven-jar-plugin']"
%pom_remove_dep junit:junit

%files -f .mfiles
%doc README.md release-notes.txt
%license license.txt

%changelog
%autochangelog
