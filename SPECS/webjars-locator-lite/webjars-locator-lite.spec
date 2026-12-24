# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           webjars-locator-lite
Version:        1.1.5
Release:        %autorelease
Summary:        Lightweight locator for versioned WebJar resources
License:        MIT
URL:            https://github.com/webjars/webjars-locator-lite
VCS:            git:https://github.com/webjars/webjars-locator-lite.git
#!RemoteAsset:  sha256:b8f3cce946e63a59ccb0bfc63d41cf10c0eef8491e2facf32846da5b752ed958
Source0:        https://codeload.github.com/webjars/webjars-locator-lite/tar.gz/refs/tags/webjars-locator-lite-%{version}#/webjars-locator-lite-webjars-locator-lite-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jspecify:jspecify)

%description
WebJars Locator Lite uses class loader resources to determine the versions
of installed WebJars without scanning the entire class path.

%prep
%autosetup -n webjars-locator-lite-webjars-locator-lite-%{version}
%pom_xpath_remove '/pom:project/pom:build|/pom:project/pom:dependencyManagement|/pom:project/pom:profiles'
%pom_xpath_remove "pom:dependency[pom:scope='test']"

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
