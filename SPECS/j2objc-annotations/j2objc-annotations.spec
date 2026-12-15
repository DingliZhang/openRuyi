# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           j2objc-annotations
Version:        3.0.0
Release:        %autorelease
Summary:        Annotations for the J2ObjC translator
License:        Apache-2.0
URL:            https://github.com/google/j2objc
VCS:            git:https://github.com/google/j2objc.git
#!RemoteAsset:  sha256:ab0f3d30190d28cad0dec718c9ea2fec4edb9388bdc701cf4476e8623ff1bfe8
Source0:        https://codeload.github.com/google/j2objc/tar.gz/refs/tags/%{version}#/j2objc-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  annotations/pom.xml

BuildRequires:  maven-local

%description
Java annotations that provide information to the J2ObjC translator about
how to generate Objective-C from Java code.

%prep
%autosetup -n j2objc-%{version}
%pom_xpath_set pom:project/pom:version %{version} annotations
%pom_remove_plugin :maven-gpg-plugin annotations
%pom_remove_plugin :maven-javadoc-plugin annotations
%pom_remove_plugin :maven-source-plugin annotations

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
