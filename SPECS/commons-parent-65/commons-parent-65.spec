# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           commons-parent-65
Version:        65
Release:        %autorelease
Summary:        Apache Commons parent POM version 65
License:        Apache-2.0
URL:            https://commons.apache.org/commons-parent-pom.html
VCS:            git:https://github.com/apache/commons-parent.git
#!RemoteAsset:  sha256:a64719dd2018b6f5f24776605b086d714a077c9059a95e1fdcc2d07c47db7398
Source0:        https://codeload.github.com/apache/commons-parent/tar.gz/refs/tags/rel/commons-parent-%{version}#/commons-parent-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:31)
BuildRequires:  mvn(org.junit:junit-bom:pom:)

%description
The Apache Commons Maven parent project provides common settings for
building and publishing Apache Commons components.

%prep
%autosetup -n commons-parent-rel-commons-parent-%{version}
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-site-plugin

%build -p
%mvn_compat_version :commons-parent %{version}

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
