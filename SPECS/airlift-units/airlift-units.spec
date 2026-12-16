# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           airlift-units
Version:        1.3
Release:        %autorelease
Summary:        Airlift duration and data size types
License:        Apache-2.0
URL:            https://github.com/airlift/units
VCS:            git:https://github.com/airlift/units.git
#!RemoteAsset:  sha256:0c090c14ef959a18bbae825b93c0ca7b60009fbf32939b1be3d4c63fa47d7170
Source0:        https://codeload.github.com/airlift/units/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(io.airlift:airbase:pom:)
BuildRequires:  mvn(javax.validation:validation-api)

%description
Units provides immutable Java types for parsing, converting and formatting
data sizes and durations, including constraints for Bean Validation.

%prep
%autosetup -n units-%{version}

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
