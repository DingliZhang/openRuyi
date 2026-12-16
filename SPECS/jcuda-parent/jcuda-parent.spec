# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jcuda-parent
Version:        12.6.0
Release:        %autorelease
Summary:        Common parent POM for the JCuda Java APIs
License:        MIT
URL:            https://github.com/jcuda/jcuda-parent
VCS:            git:https://github.com/jcuda/jcuda-parent.git
#!RemoteAsset:  sha256:22d01b8fce1ecab37e6a719604f13ef96d6368764a219a297a4f32bf7732813d
Source0:        https://codeload.github.com/jcuda/jcuda-parent/tar.gz/refs/tags/version-%{version}-RC00#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -DskipTests

BuildRequires:  maven-local

%description
The JCuda parent POM defines the compiler and packaging settings shared
by the Java interfaces to CUDA and its companion libraries.

%prep
%autosetup -n %{name}-version-%{version}-RC00
# The library build installs the API, without Maven Central attachments.
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_xpath_set "pom:configuration/pom:source" 8
%pom_xpath_set "pom:configuration/pom:target" 8

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
