# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jsonassert
Version:        1.5.3
Release:        %autorelease
Summary:        JSON comparisons for Java assertions
License:        Apache-2.0
URL:            https://github.com/skyscreamer/JSONassert
VCS:            git:https://github.com/skyscreamer/JSONassert.git
#!RemoteAsset:  sha256:771c533389d5efba59716a5d174e89a55758ed67115c7fe912907e712f336046
Source0:        https://codeload.github.com/skyscreamer/JSONassert/tar.gz/refs/tags/jsonassert-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.json:json)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JSONassert supports structural comparison of JSON objects and arrays with
customizable handling of extra fields, ordering and value comparisons.

%prep
%autosetup -n JSONassert-jsonassert-%{version}
# Use the org.json implementation of the API also provided by Android.
%pom_change_dep com.vaadin.external.google:android-json org.json:json:any
# SCM access is needed only when publishing an upstream release.
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :nexus-staging-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
