# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-mapping
Version:        3.0.0
Release:        %autorelease
Summary:        Filename mapping for Maven artifacts
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-mapping/
VCS:            git:https://github.com/apache/maven-mapping.git
#!RemoteAsset:  sha256:853af6b2e388dedc064ef5091c890812d4cf894e37d088b1c0666a6f62467fd5
Source0:        https://archive.apache.org/dist/maven/shared/maven-mapping-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)

%description
Apache Maven Mapping expands coordinate expressions into artifact file
names for Maven plugins such as the WAR plugin.

%prep
%autosetup -n %{name}-%{version}

%pom_remove_parent
%pom_xpath_inject "pom:project" "<groupId>org.apache.maven.shared</groupId>"
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:scope='test']"
%pom_xpath_remove "pom:project/pom:profiles"

%build
%mvn_build -j -f -- -Dmaven.compiler.release=8 -Dmaven.compiler.source=8 -Dmaven.compiler.target=8

%install
%mvn_install

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
