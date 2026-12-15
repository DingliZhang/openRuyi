# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jlargearrays
Version:        1.7
Release:        %autorelease
Summary:        Large primitive arrays for Java
License:        BSD-2-Clause
URL:            https://gitlab.com/visnow.org/JLargeArrays
VCS:            git:https://gitlab.com/visnow.org/JLargeArrays.git
#!RemoteAsset:  sha256:7e3363379505445880dd7b8cf13fbe3955fe62f8f823bc801a01f2c6a055a7ca
Source0:        https://gitlab.com/visnow.org/JLargeArrays/-/archive/JLargeArrays-%{version}/JLargeArrays-JLargeArrays-%{version}.tar.gz#/jlargearrays-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
JLargeArrays provides long-indexed arrays for Java applications.
It supports primitive and complex values, parallel array operations and
storage outside the Java heap.

%prep
%autosetup -n JLargeArrays-JLargeArrays-%{version}
# The JUnit assertion helper is used only by upstream tests.
rm src/main/java/org/visnow/jlargearrays/FloatingPointAsserts.java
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
