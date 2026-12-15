# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           headius-options
Version:        1.6
Release:        %autorelease
Summary:        JVM property configuration library
License:        Apache-2.0
URL:            https://github.com/headius/options
VCS:            git:https://github.com/headius/options.git
#!RemoteAsset:  sha256:b4f270db925d24d7bc70ac24a0c52e60ce2616a50eb5b2d49b7921639c1c288f
Source0:        https://codeload.github.com/headius/options/tar.gz/refs/tags/options-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
This library provides typed configuration options backed by JVM system
properties. Options can specify defaults and a set of permitted values.

%prep
%autosetup -n options-options-%{version}
cp -p %{SOURCE1} LICENSE-2.0.txt
%pom_remove_dep junit:junit

%files -f .mfiles
%doc README.md
%license LICENSE-2.0.txt

%changelog
%autochangelog
