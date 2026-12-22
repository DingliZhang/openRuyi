# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           j2objc-annotations
Version:        3.1
Release:        %autorelease
Summary:        Annotations for the J2ObjC translator
License:        Apache-2.0
URL:            https://github.com/google/j2objc
VCS:            git:https://github.com/google/j2objc.git
#!RemoteAsset:  sha256:f19e77e8a83113323f1701139701978ceb579e6f997bcb5638d15faee3e192b4
Source0:        https://codeload.github.com/google/j2objc/tar.gz/refs/tags/%{version}#/j2objc-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  annotations/pom.xml

# Guava needs this package before the system Maven build is available.
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif

%description
Java annotations that provide information to the J2ObjC translator about
how to generate Objective-C from Java code.

%prep
%autosetup -n j2objc-%{version}
%pom_xpath_set pom:project/pom:version %{version} annotations
%pom_remove_plugin :central-publishing-maven-plugin annotations
%pom_remove_plugin :maven-gpg-plugin annotations
%pom_remove_plugin :maven-javadoc-plugin annotations
%pom_remove_plugin :maven-source-plugin annotations

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
