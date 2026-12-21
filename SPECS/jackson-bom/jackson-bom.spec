# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven build plugins are declared by the consumers of this parent POM.
%global __requires_exclude_from ^%{_datadir}/maven-metadata/%{name}(-base)?[.]xml$

Name:           jackson-bom
Version:        2.23.1
Release:        %autorelease
Summary:        Maven dependency management for Jackson
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-bom
VCS:            git:https://github.com/FasterXML/jackson-bom.git
#!RemoteAsset:  sha256:5e0e802744ffa719464eab84a001ebbeacaefb7eb09ca8631ded543821adf5a5
Source0:        https://codeload.github.com/FasterXML/jackson-bom/tar.gz/refs/tags/jackson-bom-%{version}#/jackson-bom-%{version}.tar.gz
#!RemoteAsset:  sha256:c3aaf724781b64d37fd352ccbf990320f439fb537fc873d669c850ad9091755a
Source16:       https://codeload.github.com/FasterXML/jackson-bom/tar.gz/refs/tags/jackson-bom-2.16.1#/jackson-bom-2.16.1.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Jackson Base inherits the RPM build environment for component builds.
Patch2000:      2000-remove-central-publishing-from-base.patch

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-parent:pom:2.16)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-parent:pom:)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.4)
Requires:       javapackages-filesystem
Requires:       mvn(com.fasterxml.jackson:jackson-parent:pom:2.16)
Requires:       mvn(com.fasterxml.jackson:jackson-parent:pom:)

%description
The Jackson bill of materials defines compatible versions for FasterXML's
Jackson components. It can be imported by applications that use Jackson.

%package base
Summary:        Maven base POMs for Jackson components
Requires:       %{name} = %{version}-%{release}
Requires:       mvn(org.junit:junit-bom:pom:5.14.4)

%description base
The Jackson base POM supplies common build and dependency configuration for
Jackson components.

%prep
%autosetup -n jackson-bom-jackson-bom-%{version} -p1 -a 16
# Resolve the JUnit 5 import with the system BOM.
%pom_xpath_set "pom:dependency[pom:artifactId='junit-bom']/pom:version" 5.14.4 base

%build
%mvn_compat_version com.fasterxml.jackson:jackson-bom:pom:2.16.1 2.16.1
%mvn_compat_version com.fasterxml.jackson:jackson-bom:pom:%{version} "" %{version} 2.21.2
%mvn_compat_version com.fasterxml.jackson:jackson-base:pom:2.16.1 2.16.1
%mvn_compat_version com.fasterxml.jackson:jackson-base:pom:%{version} "" %{version} 2.21.2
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
