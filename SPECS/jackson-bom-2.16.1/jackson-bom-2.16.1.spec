# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven build plugins are declared by the consumers of this parent POM.
%global __maven_requires %{_bindir}/true
%global __maven_requires_opts %{nil}

Name:           jackson-bom-2.16.1
Version:        2.16.1
Release:        %autorelease
Summary:        Maven dependency management for Jackson 2.16.1
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-bom
VCS:            git:https://github.com/FasterXML/jackson-bom.git
#!RemoteAsset:  sha256:c3aaf724781b64d37fd352ccbf990320f439fb537fc873d669c850ad9091755a
Source0:        https://codeload.github.com/FasterXML/jackson-bom/tar.gz/refs/tags/jackson-bom-%{version}#/jackson-bom-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-parent:pom:2.16)
Requires:       javapackages-filesystem
Requires:       mvn(com.fasterxml.jackson:jackson-parent:pom:2.16)

%description
The Jackson bill of materials defines compatible versions for FasterXML's
Jackson components. It can be imported by applications that use Jackson.

%package base
Summary:        Maven parent for Jackson %{version} components
Requires:       %{name} = %{version}-%{release}

%description base
The Jackson base POM supplies common build and dependency configuration for
Jackson components.

%prep
%autosetup -n jackson-bom-jackson-bom-%{version}

%build
%mvn_compat_version com.fasterxml.jackson:jackson-bom %{version}
%mvn_compat_version com.fasterxml.jackson:jackson-base %{version}
%mvn_package com.fasterxml.jackson:jackson-base base
%mvn_artifact -Dtype=pom pom.xml
%mvn_artifact -Dtype=pom base/pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE

%files base -f .mfiles-base
%license LICENSE

%changelog
%autochangelog
