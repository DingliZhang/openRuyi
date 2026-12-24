# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           semver4j
Version:        6.2.0
Release:        %autorelease
Summary:        Semantic version parser and constraint evaluator for Java
License:        MIT
URL:            https://github.com/semver4j/semver4j
VCS:            git:https://github.com/semver4j/semver4j.git
#!RemoteAsset:  sha256:d27a5e8a7e7849b4084bd2fb735e941eb038e6a6df44c0c4c956e2e39304d0eb
Source0:        https://codeload.github.com/semver4j/semver4j/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jspecify:jspecify)

%description
Semver4j parses and compares semantic versions and evaluates version
ranges. Solr uses it to check API compatibility.

%prep
%autosetup
# The release job sets the project version after checkout.
%pom_xpath_set /pom:project/pom:version %{version}
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :forbiddenapis
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
