# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           airlift-slice
Version:        2.15
Release:        %autorelease
Summary:        Airlift memory and byte buffer library
License:        Apache-2.0
URL:            https://github.com/airlift/slice
VCS:            git:https://github.com/airlift/slice.git
#!RemoteAsset:  sha256:dda5fc0895802baf842587b8de4cf96f7e78af4ff68101a8c6f09a45eaf34ffe
Source0:        https://codeload.github.com/airlift/slice/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(io.airlift:airbase:pom:)

%description
Slice provides byte array and direct memory views, stream adapters and
hashing utilities for working with binary data.

%prep
%autosetup -n slice-%{version}
# Use the distribution Maven settings in the offline build.
rm .mvn/maven.config
%pom_remove_plugin :license-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
