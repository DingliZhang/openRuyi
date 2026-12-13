# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The publication extension patch matches XML with normalized whitespace.
%global _default_patch_flags %{_default_patch_flags} -l

Name:           fasterxml-oss-parent
Version:        75
Release:        %autorelease
Summary:        Maven parent POMs for FasterXML projects
License:        Apache-2.0
URL:            https://github.com/FasterXML/oss-parent
VCS:            git:https://github.com/FasterXML/oss-parent.git
#!RemoteAsset:  sha256:12144af57225dd8214139ae08b71bf47d1f76634fdcaf4338fa3960105601b90
Source0:        https://codeload.github.com/FasterXML/oss-parent/tar.gz/refs/tags/oss-parent-%{version}#/fasterxml-oss-parent-%{version}.tar.gz
#!RemoteAsset:  sha256:9000921f5f3ca2b8c8299a23cf26453e90022c26c79ce9c46a496bf883664afa
Source56:       https://codeload.github.com/FasterXML/oss-parent/tar.gz/refs/tags/oss-parent-56#/fasterxml-oss-parent-56.tar.gz
# Keep the build plugins used by FasterXML libraries in the offline build.
Patch2000:      2000-remove-publication-extensions.patch
BuildArch:      noarch
BuildSystem:    maven

# These models have no external parent or imported BOM. Each child
# selects the plugins needed for its build.
%global __requires_exclude_from ^%{_datadir}/maven-metadata/%{name}[.]xml$

BuildRequires:  diffutils
BuildRequires:  maven-local
Requires:       javapackages-filesystem
Obsoletes:      fasterxml-oss-parent-56 < 57
Obsoletes:      fasterxml-oss-parent-75 < 76

%description
The FasterXML parent POMs define shared build settings for Jackson and
other FasterXML libraries. Each release keeps its own Maven coordinates.

%prep
%autosetup -n oss-parent-oss-parent-%{version} -a 56 -p1
cp -p oss-parent-oss-parent-56/NOTICE NOTICE-56

%build
for v in 56 %{version}; do
    %mvn_compat_version "com.fasterxml:oss-parent:pom:$v" "$v"
done
%mvn_artifact -Dtype=pom oss-parent-oss-parent-56/pom.xml
%mvn_artifact -Dtype=pom pom.xml

%check
cmp oss-parent-oss-parent-56/pom.xml "%{buildroot}%{_mavenpomdir}/%{name}/oss-parent-56.pom"
cmp pom.xml "%{buildroot}%{_mavenpomdir}/%{name}/oss-parent-%{version}.pom"

%files -f .mfiles
%doc README.creole
%license LICENSE NOTICE NOTICE-56

%changelog
%autochangelog
