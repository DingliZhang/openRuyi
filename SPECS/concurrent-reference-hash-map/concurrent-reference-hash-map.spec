# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           concurrent-reference-hash-map
Version:        1.1.0
Release:        %autorelease
Summary:        Concurrent map with selectable reference strengths for Java
License:        Apache-2.0
URL:            https://github.com/coursier/concurrent-reference-hash-map
VCS:            git:https://github.com/coursier/concurrent-reference-hash-map.git
#!RemoteAsset:  sha256:739c54954eea016d4e9a8aa24100ba899035404db634c192e0ab1da669973475
Source0:        https://codeload.github.com/coursier/concurrent-reference-hash-map/tar.gz/refs/tags/v%{version}#/concurrent-reference-hash-map-%{version}.tar.gz
#!RemoteAsset:  sha256:21096686f9964694db1b8f16f471c3b9b8fb278e390950fac683760c4a6f0816
Source1:        https://maven.aliyun.com/repository/central/io/github/alexarchambault/concurrent-reference-hash-map/%{version}/concurrent-reference-hash-map-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
ConcurrentReferenceHashMap supports weak, soft and strong references
for the keys and values of a thread-safe Java map.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
