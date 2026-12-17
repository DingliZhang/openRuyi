# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           airlift-slice
Version:        0.34
Release:        %autorelease
Summary:        Airlift memory and byte buffer library
License:        Apache-2.0
URL:            https://github.com/airlift/slice
VCS:            git:https://github.com/airlift/slice.git
#!RemoteAsset:  sha256:b2a3eabe1130970e9bbcd575ac2ed58349a496608fe16511a3217c9164d1d776
Source0:        https://codeload.github.com/airlift/slice/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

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
# JOL now reports object sizes as long.
sed -E -i 's/(ClassLayout[.]parseClass[(][^;]+[)][.]instanceSize[(][)])/Math.toIntExact(\1)/g' src/main/java/io/airlift/slice/*.java

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
