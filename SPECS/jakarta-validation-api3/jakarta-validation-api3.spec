# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-validation-api3
Version:        3.1.1
Release:        %autorelease
Summary:        Jakarta Validation API for the jakarta.validation namespace
License:        Apache-2.0
URL:            https://github.com/jakartaee/validation
VCS:            git:https://github.com/jakartaee/validation.git
#!RemoteAsset:  sha256:d695faad2efaf7c9b42addefc1953cae6d752e71973efe66d790bf8d33693103
Source0:        https://codeload.github.com/jakartaee/validation/tar.gz/refs/tags/%{version}#/validation-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)

%description
Jakarta Validation 3 provides the jakarta.validation interfaces and
annotations for declaring constraints on Java objects and methods.

%prep
%autosetup -n validation-%{version}
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%mvn_compat_version jakarta.validation:jakarta.validation-api 3 %{version}

%files -f .mfiles
%doc README.md
%license license.txt NOTICE.md

%changelog
%autochangelog
