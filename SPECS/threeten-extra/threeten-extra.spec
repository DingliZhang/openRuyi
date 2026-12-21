# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           threeten-extra
Version:        1.11.0
Release:        %autorelease
Summary:        Additional date and time types for java.time
License:        BSD-3-Clause
URL:            https://www.threeten.org/threeten-extra/
VCS:            git:https://github.com/ThreeTen/threeten-extra.git
#!RemoteAsset:  sha256:eca6f50eed622605a85ae7efd1910eb0c3413852614be50385fa1d34afe3e514
Source0:        https://codeload.github.com/ThreeTen/threeten-extra/tar.gz/refs/tags/v%{version}#/threeten-extra-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.joda:joda-convert)

%description
ThreeTen-Extra extends the Java date and time API with additional
calendar systems, temporal fields, intervals, and other value types.

%prep
%autosetup
%pom_xpath_remove pom:dependencyManagement
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']"
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
# Compile the library and module descriptor together on the system JDK.
%pom_xpath_remove pom:profiles
%pom_xpath_set pom:properties/pom:maven.compiler.source 11
%pom_xpath_set pom:properties/pom:maven.compiler.target 11

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
