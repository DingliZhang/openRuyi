# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven build plugins are declared by the consumers of this parent POM.
%global __maven_requires %{_bindir}/true
%global __maven_requires_opts %{nil}

Name:           jackson-bom
Version:        2.21.2
Release:        %autorelease
Summary:        Maven dependency management for Jackson 2.21.2
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-bom
VCS:            git:https://github.com/FasterXML/jackson-bom.git
#!RemoteAsset:  sha256:4458999c9dd9d8ed1bdfd041f91ee34aa7c707402c7aae5166e1b64f83a4cd44
Source0:        https://codeload.github.com/FasterXML/jackson-bom/tar.gz/refs/tags/jackson-bom-%{version}#/jackson-bom-%{version}.tar.gz
# Jackson Base inherits the RPM build environment for component builds.
Patch2000:      2000-remove-central-publishing-from-base.patch
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-parent:pom:2.21)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.1)
Requires:       javapackages-filesystem
Requires:       mvn(com.fasterxml.jackson:jackson-parent:pom:2.21)
# XMvn publishes SYSTEM separately from the unversioned RPM capability.
Provides:       mvn(com.fasterxml.jackson:jackson-bom:pom:) = %{version}

%description
The Jackson bill of materials defines compatible versions for FasterXML's
Jackson components. It can be imported by applications that use Jackson.

%package base
Summary:        Maven parent for Jackson %{version} components
Requires:       %{name} = %{version}-%{release}
Requires:       mvn(org.junit:junit-bom:pom:5.14.1)

%description base
The Jackson base POM supplies common build and dependency configuration for
Jackson components.

%prep
%autosetup -n jackson-bom-jackson-bom-%{version} -p1

%build
%mvn_compat_version com.fasterxml.jackson:jackson-bom SYSTEM %{version}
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
