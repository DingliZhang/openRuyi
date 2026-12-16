# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           pemja
Version:        0.5.8
Release:        %autorelease
Summary:        Java interface for calling Python code with PemJa
License:        Apache-2.0
URL:            https://github.com/alibaba/pemja
VCS:            git:https://github.com/alibaba/pemja.git
#!RemoteAsset:  sha256:58e68f95b634aba93fbff901a80d8e099e3c692f39d35449d9b649c4c694bb1b
Source0:        https://codeload.github.com/alibaba/pemja/tar.gz/refs/tags/release-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j-impl)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
PemJa allows Java programs to create Python interpreters and exchange
objects across languages. This package provides its Java API. Running
an interpreter requires the matching PemJa Python extension.

%prep
%autosetup -n %{name}-release-%{version}
# Publication and source formatting are outside the offline build.
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :spotless-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
