# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is in the Maven toolchain dependency closure.
%bcond bootstrap 1

Name:           maven-archiver
Version:        3.7.0
Release:        %autorelease
Summary:        Maven archive assembly library
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-archiver/
VCS:            git:https://github.com/apache/maven-archiver.git
#!RemoteAsset:  sha256:97f33443a35d8627a5dd4a25c1157b610cdd93b6c9959a777495362741a7855a
Source0:        https://archive.apache.org/dist/maven/shared/%{name}-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  unzip
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
%endif

%description
Creates archives and manifests for Maven packaging plugins.

%prep
%autosetup

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
