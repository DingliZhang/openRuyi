# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The parent POM has no runtime classes. Children declare their build plugins.
%global __maven_requires %{_bindir}/true
%global __maven_requires_opts %{nil}

Name:           apache-parent-16
Version:        16
Release:        %autorelease
Summary:        Apache Maven parent POM version %{version}
License:        Apache-2.0
URL:            https://www.apache.org/
#!RemoteAsset:  sha256:9f85ff2fd7d6cb3097aa47fb419ee7f0ebe869109f98aba9f4eca3f49e74a40e
Source0:        https://maven.aliyun.com/repository/central/org/apache/apache/%{version}/apache-16.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
Requires:       javapackages-filesystem

%description
The Apache Maven parent POM provides build and release configuration
for projects inheriting parent version %{version}.

%prep
%autosetup -c -T
cp -p %{SOURCE0} pom.xml
cp -p %{SOURCE1} LICENSE-2.0.txt

%build
%mvn_artifact -Dtype=pom pom.xml
%mvn_compat_version :apache %{version}

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
