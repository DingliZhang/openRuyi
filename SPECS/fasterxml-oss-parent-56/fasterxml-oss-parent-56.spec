# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven build plugins are declared by the consumers of this parent POM.
%global __maven_requires %{_bindir}/true
%global __maven_requires_opts %{nil}

Name:           fasterxml-oss-parent-56
Version:        56
Release:        %autorelease
Summary:        FasterXML OSS parent POM version 56
License:        Apache-2.0
URL:            https://github.com/FasterXML/oss-parent
VCS:            git:https://github.com/FasterXML/oss-parent.git
#!RemoteAsset:  sha256:9000921f5f3ca2b8c8299a23cf26453e90022c26c79ce9c46a496bf883664afa
Source0:        https://codeload.github.com/FasterXML/oss-parent/tar.gz/refs/tags/oss-parent-%{version}#/fasterxml-oss-parent-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
Requires:       javapackages-filesystem

%description
The FasterXML OSS Maven parent provides shared build configuration for
FasterXML projects, including the Jackson family.

%prep
%autosetup -n oss-parent-oss-parent-%{version}

%build
%mvn_compat_version com.fasterxml:oss-parent %{version}
%mvn_artifact -Dtype=pom pom.xml

%files -f .mfiles
%doc README.creole
%license LICENSE NOTICE

%changelog
%autochangelog
