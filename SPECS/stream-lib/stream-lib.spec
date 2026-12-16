# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           stream-lib
Version:        2.9.8
Release:        %autorelease
Summary:        Streaming algorithms for cardinality and frequency estimation
License:        Apache-2.0
URL:            https://github.com/addthis/stream-lib
VCS:            git:https://github.com/addthis/stream-lib.git
#!RemoteAsset:  sha256:b2a48d89f150545eed41ca4cdfcc1ec4730a107b67b61ddede6bdf6ae4417d1e
Source0:        https://codeload.github.com/addthis/stream-lib/tar.gz/refs/tags/v%{version}#/stream-lib-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(it.unimi.dsi:fastutil)

%description
Stream Lib provides approximate counters, quantile estimators and
probabilistic data structures including HyperLogLog and Count-Min Sketch.

%prep
%autosetup
%pom_remove_parent

%files -f .mfiles
%doc README.mdown
%license LICENSE.txt NOTICE.txt 3rd_party_licenses.txt

%changelog
%autochangelog
