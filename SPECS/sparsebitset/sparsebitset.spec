# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           sparsebitset
Version:        1.3
Release:        %autorelease
Summary:        Sparse bit set implementation for Java
License:        Apache-2.0
URL:            https://github.com/brettwooldridge/SparseBitSet
VCS:            git:https://github.com/brettwooldridge/SparseBitSet.git
#!RemoteAsset:  sha256:a260f476cc753a5b0d94b32ccb72f56e6519310b30b7fa29d7157735bc850b67
Source0:        https://codeload.github.com/brettwooldridge/SparseBitSet/tar.gz/refs/tags/SparseBitSet-%{version}#/SparseBitSet-SparseBitSet-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
SparseBitSet stores large indexed sets of bits using a hierarchical array
that allocates space for nonzero regions as needed.

%prep
%autosetup -n SparseBitSet-SparseBitSet-%{version}
%pom_xpath_remove "/pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId!='maven-jar-plugin']|/pom:project/pom:parent|/pom:project/pom:profiles"
%pom_remove_dep junit:junit

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
