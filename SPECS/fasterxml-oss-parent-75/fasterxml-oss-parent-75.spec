# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Allow package patches to normalize upstream XML whitespace.
%global _default_patch_flags %{_default_patch_flags} -l

# Maven build plugins are declared by the consumers of this parent POM.
%global __maven_requires %{_bindir}/true
%global __maven_requires_opts %{nil}

Name:           fasterxml-oss-parent-75
Version:        75
Release:        %autorelease
Summary:        FasterXML OSS parent POM version 75
License:        Apache-2.0
URL:            https://github.com/FasterXML/oss-parent
VCS:            git:https://github.com/FasterXML/oss-parent.git
#!RemoteAsset:  sha256:12144af57225dd8214139ae08b71bf47d1f76634fdcaf4338fa3960105601b90
Source0:        https://codeload.github.com/FasterXML/oss-parent/tar.gz/refs/tags/oss-parent-%{version}#/fasterxml-oss-parent-%{version}.tar.gz
# Keep the build plugins used by FasterXML libraries in the offline build.
Patch2000:      2000-remove-publication-extensions.patch
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
Requires:       javapackages-filesystem

%description
The FasterXML OSS Maven parent provides shared build configuration for
FasterXML projects, including the Jackson family.

%prep
%autosetup -n oss-parent-oss-parent-%{version} -p1

%build
%mvn_compat_version com.fasterxml:oss-parent %{version}
%mvn_artifact -Dtype=pom pom.xml

%files -f .mfiles
%doc README.creole
%license LICENSE NOTICE

%changelog
%autochangelog
