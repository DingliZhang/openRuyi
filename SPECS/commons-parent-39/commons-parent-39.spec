# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The parent POM has no runtime classes. Children declare their build plugins.
%global __maven_requires %{_bindir}/true
%global __maven_requires_opts %{nil}

Name:           commons-parent-39
Version:        39
Release:        %autorelease
Summary:        Apache Commons Maven parent POM version %{version}
License:        Apache-2.0
URL:            https://www.apache.org/
#!RemoteAsset:  sha256:87cd27e1a02a5c3eb6d85059ce98696bb1b44c2b8b650f0567c86df60fa61da7
Source0:        https://maven.aliyun.com/repository/central/org/apache/commons/commons-parent/%{version}/commons-parent-39.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:16)
Requires:       mvn(org.apache:apache:pom:16)
Requires:       javapackages-filesystem

%description
The Apache Commons Maven parent POM provides build and release configuration
for projects inheriting parent version %{version}.

%prep
%autosetup -c -T
cp -p %{SOURCE0} pom.xml
cp -p %{SOURCE1} LICENSE-2.0.txt

%build
%mvn_artifact -Dtype=pom pom.xml
%mvn_compat_version :commons-parent %{version}

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
