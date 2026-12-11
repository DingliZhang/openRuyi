# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           mojo-parent-80
Version:        80
Release:        %autorelease
Summary:        MojoHaus parent POM version 80
License:        Apache-2.0
URL:            https://www.mojohaus.org/mojo-parent/
VCS:            git:https://github.com/mojohaus/mojo-parent.git
#!RemoteAsset:  sha256:2841d58c4bdd2d6ae83f27599927bcfedf1e49893d44f5729835a3155cdc0130
Source0:        https://codeload.github.com/mojohaus/mojo-parent/tar.gz/refs/tags/%{version}#/mojo-parent-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.junit:junit-bom:pom:)

%description
The Maven parent project used by MojoHaus plugins and components.

%prep
%autosetup -n mojo-parent-%{version}
cp -p %{SOURCE1} LICENSE
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :spotless-maven-plugin

%build -p
%mvn_compat_version :mojo-parent %{version}

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
