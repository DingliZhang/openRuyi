# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-invoker
Version:        3.3.0
Release:        %autorelease
Summary:        API for invoking Maven builds
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-invoker/
VCS:            git:https://github.com/apache/maven-invoker.git
#!RemoteAsset:  sha256:c1b3f56b4342c78f3ecc2144b720a8ce40cb422e7cd3590e36d43ea1debbf110
Source0:        https://archive.apache.org/dist/maven/shared/%{name}-%{version}-source-release.zip

BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)

%description
Apache Maven Invoker runs Maven builds from Java with configurable working
directories, repositories, settings, goals, and output handling.

%prep
%autosetup

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
