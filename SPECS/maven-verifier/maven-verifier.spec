# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 2.0.0-M1

Name:           maven-verifier
Version:        2.0.0~M1
Release:        %autorelease
Summary:        Integration test utilities for Maven projects
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-verifier/
VCS:            git:https://github.com/apache/maven-verifier.git
#!RemoteAsset:  sha256:f3f90b7672698e66583e86e676771fd339bd84a51514e818a064a6defa903bf1
Source0:        https://archive.apache.org/dist/maven/shared/%{name}-%{upstream_version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:37)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  unzip

%description
Maven Verifier runs Maven projects and checks the build log, output
files, artifact paths, and exit status.

%prep
%autosetup -n %{name}-%{upstream_version}

# The integration suite launches Maven with the old Resolver HTTP transport.
%pom_xpath_remove "pom:dependency[pom:scope='test']"

install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
