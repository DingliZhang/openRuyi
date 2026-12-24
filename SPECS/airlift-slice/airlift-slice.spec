# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           airlift-slice
# Presto requires the primitive array views and UnsafeSlice API removed in 2.x.
Version:        0.47
Release:        %autorelease
Summary:        Airlift memory and byte buffer library
License:        Apache-2.0
URL:            https://github.com/airlift/slice
VCS:            git:https://github.com/airlift/slice.git
#!RemoteAsset:  sha256:fb1b404ec311353d3b37c739f3f7ddd85f91a541ae2ff3f3802b007329979b74
Source0:        https://codeload.github.com/airlift/slice/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(io.airlift:airbase:pom:)
BuildRequires:  mvn(org.openjdk.jol:jol-core)

%description
Slice provides byte array and direct memory views, stream adapters and
hashing utilities for working with binary data.

%prep
%autosetup -n slice-%{version}
%pom_remove_plugin :license-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
