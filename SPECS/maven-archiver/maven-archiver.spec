# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is in the Maven toolchain dependency closure.
%bcond bootstrap 1

Name:           maven-archiver
Version:        3.6.2
Release:        %autorelease
Summary:        Maven archive assembly library
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-archiver/
VCS:            git:https://github.com/apache/maven-archiver.git
# Use the Aliyun mirror of Maven Central for OBS source downloads.
#!RemoteAsset:  sha256:7afcbc38b650dda4cd07168e792f8d5137ae630fc10ea31135735e0da04aee47
Source0:        https://maven.aliyun.com/repository/central/org/apache/maven/maven-archiver/%{version}/maven-archiver-%{version}-source-release.zip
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
%autosetup -n maven-archiver-%{version} -p1

%pom_remove_dep :junit-bom

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
