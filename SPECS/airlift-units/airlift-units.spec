# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           airlift-units
Version:        1.17
Release:        %autorelease
Summary:        Airlift duration and data size types
License:        Apache-2.0
URL:            https://github.com/airlift/units
VCS:            git:https://github.com/airlift/units.git
#!RemoteAsset:  sha256:666efd989bc54b6b4ee09983cf5b83b60196dbf4fb617e5db35e15671ab99138
Source0:        https://codeload.github.com/airlift/units/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(io.airlift:airbase:pom:)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)

%description
Units provides immutable Java types for parsing, converting and formatting
data sizes and durations, including constraints for Bean Validation.

%prep
%autosetup -n units-%{version}
# The optional Takari scheduler is unnecessary for this single module.
rm .mvn/extensions.xml
sed -i '/^-b$/,+1d' .mvn/maven.config
%pom_remove_plugin :maven-surefire-plugin
%pom_change_dep jakarta.validation:jakarta.validation-api ::3

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
