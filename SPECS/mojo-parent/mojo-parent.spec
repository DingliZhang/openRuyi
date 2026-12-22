# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Plugin dependencies belong to the consumers of this build model.
%global __requires_exclude_from ^%{_datadir}/maven-metadata/%{name}[.]xml$

Name:           mojo-parent
Version:        98
Release:        %autorelease
Summary:        MojoHaus parent POM
License:        Apache-2.0
URL:            https://www.mojohaus.org/mojo-parent/
VCS:            git:https://github.com/mojohaus/mojo-parent.git
#!RemoteAsset:  sha256:005da10904f9f7c1b1b007f39a9e38c6624c4d75c03bda15e03b88a4edcf47c0
Source0:        https://codeload.github.com/mojohaus/mojo-parent/tar.gz/refs/tags/%{version}#/mojo-parent-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
#!RemoteAsset:  sha256:2841d58c4bdd2d6ae83f27599927bcfedf1e49893d44f5729835a3155cdc0130
Source80:       https://codeload.github.com/mojohaus/mojo-parent/tar.gz/refs/tags/80#/mojo-parent-80.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
BuildRequires:  mvn(org.junit:junit-bom:pom:5.10.2)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.5)
Requires:       javapackages-filesystem
Requires:       mvn(org.junit:junit-bom:pom:5.10.2)
Requires:       mvn(org.junit:junit-bom:pom:5.14.5)

%description
The Maven parent project used by MojoHaus plugins and components.

%prep
%autosetup -n mojo-parent-%{version} -a 80
cp -p %{SOURCE1} LICENSE
# Njord stages releases in remote Maven repositories.
%pom_xpath_remove pom:project/pom:build/pom:extensions

%build
# Install the upstream parent without running its distribution goals.
%mvn_artifact -Dtype=pom pom.xml
%mvn_artifact -Dtype=pom mojo-parent-80/pom.xml
%mvn_compat_version :mojo-parent:pom:%{version} "" %{version}
%mvn_compat_version :mojo-parent:pom:80 80

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
