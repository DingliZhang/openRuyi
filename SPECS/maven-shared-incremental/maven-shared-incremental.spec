# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is in the Maven toolchain dependency closure.
%bcond bootstrap 1

Name:           maven-shared-incremental
Version:        1.1
Release:        %autorelease
Summary:        Incremental build state for Maven plugins
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-shared-incremental/
VCS:            git:https://github.com/apache/maven-shared-incremental.git
# Use the Aliyun mirror of Maven Central for OBS source downloads.
#!RemoteAsset:  sha256:e6a4953a76b51c0643d132bd92e00f40c337329b9af42ffe842a3dcfb5b3c40e
Source0:        https://maven.aliyun.com/repository/central/org/apache/maven/shared/maven-shared-incremental/%{version}/maven-shared-incremental-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  unzip
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
%endif

%description
Provides the incremental build helpers used by the Maven compiler plugin.

%prep
%autosetup -n maven-shared-incremental-%{version} -p1

# Current Plexus components supply the needed component APIs.
%pom_remove_dep :plexus-component-api

# The 2013 parent supplies release settings for the original project.
%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>org.apache.maven.shared</groupId>'

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
