# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven build plugins are declared by the consumers of this parent POM.
%global __requires_exclude_from ^%{_datadir}/maven-metadata/%{name}[.]xml$

Name:           jackson-parent
Version:        2.21
Release:        %autorelease
Summary:        Maven parent POMs for Jackson
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-parent
VCS:            git:https://github.com/FasterXML/jackson-parent.git
#!RemoteAsset:  sha256:c29fde4c5f4248683dd291218c98692c069b08c4b11ca9c747c0eee716e3c3a2
Source0:        https://codeload.github.com/FasterXML/jackson-parent/tar.gz/refs/tags/jackson-parent-%{version}#/jackson-parent-%{version}.tar.gz
#!RemoteAsset:  sha256:49b54de5c4f53297eb1f65cd1c4783e61c3633a583e878c90c8a8d7a622d1d19
Source16:       https://codeload.github.com/FasterXML/jackson-parent/tar.gz/refs/tags/jackson-parent-2.16#/jackson-parent-2.16.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml:oss-parent:pom:56)
BuildRequires:  mvn(com.fasterxml:oss-parent:pom:)
Requires:       javapackages-filesystem
Requires:       mvn(com.fasterxml:oss-parent:pom:56)
Requires:       mvn(com.fasterxml:oss-parent:pom:)
Obsoletes:      jackson-parent-2.16 < 2.17

%description
Jackson's Maven parent configures the common build for Jackson modules.
It also supplies the parent configuration for the Jackson BOM.

%prep
%autosetup -n jackson-parent-jackson-parent-%{version} -a 16
cp -p %{SOURCE1} LICENSE

%build
%mvn_compat_version com.fasterxml.jackson:jackson-parent:pom:2.16 2.16
%mvn_compat_version com.fasterxml.jackson:jackson-parent:pom:%{version} "" %{version}
%mvn_artifact -Dtype=pom jackson-parent-jackson-parent-2.16/pom.xml
%mvn_artifact -Dtype=pom pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
