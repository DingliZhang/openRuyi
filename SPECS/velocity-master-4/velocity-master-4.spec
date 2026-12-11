# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global __maven_requires %{_bindir}/true
%global __maven_requires_opts %{nil}

Name:           velocity-master-4
Version:        4
Release:        %autorelease
Summary:        Apache Velocity Maven parent POM version 4
License:        Apache-2.0
URL:            https://velocity.apache.org/
VCS:            git:https://github.com/apache/velocity-master.git
#!RemoteAsset:  sha256:8f306f86555e2f61aa29a279e7e64c1b6397a28460f980bd124c6930ec7e12e4
Source0:        https://codeload.github.com/apache/velocity-master/tar.gz/refs/tags/velocity-master-%{version}#/velocity-master-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:23)
Requires:       javapackages-filesystem
Requires:       mvn(org.apache:apache:pom:23)

%description
The Apache Velocity parent POM defines the Maven toolchain settings shared by
Velocity engine and tools releases.

%prep
%autosetup -n velocity-master-velocity-master-%{version}
cp -p %{SOURCE1} LICENSE

%build
%mvn_compat_version org.apache.velocity:velocity-master %{version}
%mvn_artifact -Dtype=pom pom/pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
