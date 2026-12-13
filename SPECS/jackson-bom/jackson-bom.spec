# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven build plugins are declared by the consumers of this parent POM.
%global __requires_exclude_from ^%{_datadir}/maven-metadata/%{name}(-base)?[.]xml$

Name:           jackson-bom
Version:        2.21.2
Release:        %autorelease
Summary:        Maven dependency management for Jackson
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-bom
VCS:            git:https://github.com/FasterXML/jackson-bom.git
#!RemoteAsset:  sha256:4458999c9dd9d8ed1bdfd041f91ee34aa7c707402c7aae5166e1b64f83a4cd44
Source0:        https://codeload.github.com/FasterXML/jackson-bom/tar.gz/refs/tags/jackson-bom-%{version}#/jackson-bom-%{version}.tar.gz
#!RemoteAsset:  sha256:c3aaf724781b64d37fd352ccbf990320f439fb537fc873d669c850ad9091755a
Source16:       https://codeload.github.com/FasterXML/jackson-bom/tar.gz/refs/tags/jackson-bom-2.16.1#/jackson-bom-2.16.1.tar.gz
# Jackson Base inherits the RPM build environment for component builds.
Patch2000:      2000-remove-central-publishing-from-base.patch
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-parent:pom:2.16)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-parent:pom:2.21)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.1)
Requires:       javapackages-filesystem
Requires:       mvn(com.fasterxml.jackson:jackson-parent:pom:2.16)
Requires:       mvn(com.fasterxml.jackson:jackson-parent:pom:2.21)
# XMvn publishes SYSTEM separately from the unversioned RPM capability.
Provides:       mvn(com.fasterxml.jackson:jackson-bom:pom:) = %{version}
Obsoletes:      jackson-bom-2.16.1 < 2.17

%description
The Jackson bill of materials defines compatible versions for FasterXML's
Jackson components. It can be imported by applications that use Jackson.

%package base
Summary:        Maven base POMs for Jackson components
Requires:       %{name} = %{version}-%{release}
Requires:       mvn(org.junit:junit-bom:pom:5.14.1)
Obsoletes:      jackson-bom-2.16.1-base < 2.17

%description base
The Jackson base POM supplies common build and dependency configuration for
Jackson components.

%prep
%autosetup -n jackson-bom-jackson-bom-%{version} -p1 -a 16

%build
%mvn_compat_version com.fasterxml.jackson:jackson-bom:pom:2.16.1 2.16.1
%mvn_compat_version com.fasterxml.jackson:jackson-bom:pom:%{version} SYSTEM %{version}
for v in 2.16.1 %{version}; do
    %mvn_compat_version "com.fasterxml.jackson:jackson-base:pom:$v" "$v"
done
%mvn_package com.fasterxml.jackson:jackson-base base
%mvn_artifact -Dtype=pom jackson-bom-jackson-bom-2.16.1/pom.xml
%mvn_artifact -Dtype=pom jackson-bom-jackson-bom-2.16.1/base/pom.xml
%mvn_artifact -Dtype=pom pom.xml
%mvn_artifact -Dtype=pom base/pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE

%files base -f .mfiles-base
%license LICENSE

%changelog
%autochangelog
