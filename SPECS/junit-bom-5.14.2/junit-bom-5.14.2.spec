# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           junit-bom-5.14.2
Version:        5.14.2
Release:        %autorelease
Summary:        Maven dependency management for JUnit 5.14.2
License:        EPL-2.0
URL:            https://junit.org/junit5/
VCS:            git:https://github.com/junit-team/junit5.git
# Use the Maven Central mirror reachable by the OBS source service.
#!RemoteAsset:  sha256:ed2dcc7855bd460bccc93a1bf0c962e63b566ff7d8f1ded0f1f2593ba8183aaf
Source0:        https://maven.aliyun.com/repository/central/org/junit/junit-bom/%{version}/junit-bom-%{version}.pom
#!RemoteAsset:  sha256:5aa4cd44c111add178d1c2e2fe36d58a484012c80167df925f826cd64d411bf0
Source1:        https://raw.githubusercontent.com/junit-team/junit5/r%{version}/LICENSE.md
BuildArch:      noarch

BuildRequires:  maven-local

%description
The JUnit 5.14.2 bill of materials aligns the Maven dependency versions
for JUnit Jupiter, JUnit Platform, and JUnit Vintage.

%prep
%setup -q -c -T
cp -p %{SOURCE0} pom.xml
cp -p %{SOURCE1} LICENSE.md

%build
%mvn_compat_version org.junit:junit-bom %{version}
%mvn_artifact -Dtype=pom pom.xml

%install
%mvn_install

%files -f .mfiles
%license LICENSE.md

%changelog
%autochangelog
