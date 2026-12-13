# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           velocity-master
Version:        7
Release:        %autorelease
Summary:        Maven parent POMs for Apache Velocity projects
License:        Apache-2.0
URL:            https://velocity.apache.org/
VCS:            git:https://github.com/apache/velocity-master.git
#!RemoteAsset:  sha256:5d1ac1be51a9a301ea2a91a1c77a2711415d77c6d7bfa9c5249c3aebcefb3fbc
Source0:        https://codeload.github.com/apache/velocity-master/tar.gz/refs/tags/velocity-master-%{version}#/velocity-master-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
#!RemoteAsset:  sha256:8f306f86555e2f61aa29a279e7e64c1b6397a28460f980bd124c6930ec7e12e4
Source4:        https://codeload.github.com/apache/velocity-master/tar.gz/refs/tags/velocity-master-4#/velocity-master-4.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Plugins are selected by the children. Preserve the external parents
# needed to load both models without pulling in Velocity itself.
%global __requires_exclude_from ^%{_datadir}/maven-metadata/%{name}[.]xml$

BuildRequires:  diffutils
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.apache:apache:pom:33)
Requires:       javapackages-filesystem
Requires:       mvn(org.apache:apache:pom:23)
Requires:       mvn(org.apache:apache:pom:33)
Obsoletes:      velocity-master-4 < 5
Obsoletes:      velocity-master-7 < 8

%description
Apache Velocity components inherit these parent POMs. The two releases
retain their own build settings and Apache parent versions.

%prep
%autosetup -c -a 4
cp -p %{SOURCE1} LICENSE

%build
for v in 4 %{version}; do
    %mvn_compat_version "org.apache.velocity:velocity-master:pom:$v" "$v"
    %mvn_artifact -Dtype=pom "velocity-master-velocity-master-$v/pom/pom.xml"
done

%check
for v in 4 %{version}; do
    cmp "velocity-master-velocity-master-$v/pom/pom.xml" \
        "%{buildroot}%{_mavenpomdir}/%{name}/velocity-master-$v.pom"
done

%files -f .mfiles
%doc velocity-master-velocity-master-%{version}/README.md
%license LICENSE

%changelog
%autochangelog
