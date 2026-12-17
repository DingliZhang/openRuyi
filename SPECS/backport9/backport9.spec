# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           backport9
Version:        1.12
Release:        %autorelease
Summary:        Compatibility utilities for Java 9 APIs
License:        Apache-2.0
URL:            https://github.com/headius/backport9
VCS:            git:https://github.com/headius/backport9.git
#!RemoteAsset:  sha256:5308519f5712057cdacf94c6633bbafbcef035b669e6ec66e8a4d9cca937521a
Source0:        https://codeload.github.com/headius/backport9/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Backport9 helps Java libraries use newer features such as the module
system while preserving compatibility with Java 8.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_dep junit:junit

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
