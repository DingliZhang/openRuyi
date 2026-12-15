# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is in the Maven toolchain dependency closure.
%bcond bootstrap 1

Name:           maven-shared-utils
Version:        3.4.2
Release:        %autorelease
Summary:        Shared utility library for Maven components
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-shared-utils
VCS:            git:https://github.com/apache/maven-shared-utils.git
# Use the Aliyun mirror of Maven Central for OBS source downloads.
#!RemoteAsset:  sha256:0b72bbf60911e17398e9c0ce29866e4f13a26e8da4aa2e8304e73152ac4d4ef3
Source0:        https://maven.aliyun.com/repository/central/org/apache/maven/shared/maven-shared-utils/%{version}/maven-shared-utils-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  unzip
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.fusesource.jansi:jansi)
BuildRequires:  mvn(org.hamcrest:hamcrest-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%endif

%description
Provides common utility classes for Maven and its plugins.

%prep
%autosetup -n maven-shared-utils-%{version} -p1

# CaseTest exercises Commons Text, which is outside the initial toolchain.
%pom_remove_dep org.apache.commons:commons-text
rm src/test/java/org/apache/maven/shared/utils/CaseTest.java

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
