# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jtransforms
Version:        3.2
Release:        %autorelease
Summary:        Fast Fourier transforms in Java
License:        BSD-2-Clause
URL:            https://github.com/wendykierp/JTransforms
VCS:            git:https://github.com/wendykierp/JTransforms.git
#!RemoteAsset:  sha256:905ba36316577b4d4bfb9d497d5d0afe77d3b0d50c9d7f1faf47c5a29ad71e22
Source0:        https://codeload.github.com/wendykierp/JTransforms/tar.gz/refs/tags/JTransforms-%{version}#/JTransforms-JTransforms-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.visnow:JLargeArrays)

%description
JTransforms implements fast Fourier, cosine, sine and Hartley
transforms in one, two and three dimensions. It supports single and
double precision data and parallel execution.

%prep
%autosetup -n JTransforms-JTransforms-%{version}
%pom_remove_dep junit:junit
%pom_remove_plugin :maven-shade-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :central-publishing-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
