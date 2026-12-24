# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-pool-1
Version:        1.6
Release:        %autorelease
Summary:        Legacy Apache Commons object pooling API
License:        Apache-2.0
URL:            https://github.com/apache/commons-pool
VCS:            git:https://github.com/apache/commons-pool.git
#!RemoteAsset:  sha256:8b1e3d4dc8330c9d8e0b2bc0a376b2919cb87e3d300af6acbad6414d5bd80b28
Source0:        https://codeload.github.com/apache/commons-pool/tar.gz/refs/tags/POOL_1_6#/commons-pool-POOL_1_6.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
The original Commons Pool API supports object pools and keyed object
pools. It provides the org.apache.commons.pool namespace for applications
using the original API.

%prep
%autosetup -n commons-pool-POOL_1_6
# Keep the original source directory without the obsolete site and assembly plugins.
%pom_xpath_remove '/pom:project/pom:parent|/pom:project/pom:build|/pom:project/pom:reporting|/pom:project/pom:profiles'
%pom_remove_dep junit:junit
%pom_xpath_inject pom:project '<build><sourceDirectory>src/java</sourceDirectory></build>'

%files -f .mfiles
%doc README.txt RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
