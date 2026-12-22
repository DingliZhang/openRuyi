# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           velocity-master
Version:        8
Release:        %autorelease
Summary:        Maven parent POMs for Apache Velocity projects
License:        Apache-2.0
URL:            https://velocity.apache.org/
VCS:            git:https://github.com/apache/velocity-master.git
#!RemoteAsset:  sha256:002372d26183b16246173ceb688d381dc470dbf6e73991b24545480c4c5ec4ab
Source0:        https://codeload.github.com/apache/velocity-master/tar.gz/refs/tags/velocity-master-%{version}#/velocity-master-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
#!RemoteAsset:  sha256:8f306f86555e2f61aa29a279e7e64c1b6397a28460f980bd124c6930ec7e12e4
Source4:        https://codeload.github.com/apache/velocity-master/tar.gz/refs/tags/velocity-master-4#/velocity-master-4.tar.gz
# Velocity Engine still requires the original 7 parent model.
#!RemoteAsset:  sha256:351419cb5450240d4ce102c3de4e4a841f0bd7511eb659d8634b1305cf955b24
Source7:        https://raw.githubusercontent.com/apache/velocity-master/velocity-master-7/pom/pom.xml#/velocity-master-7.pom
BuildArch:      noarch
BuildSystem:    maven

# Plugins are selected by the children. Preserve the external parents
# needed to load all models without pulling in Velocity itself.
%global __requires_exclude_from ^%{_datadir}/maven-metadata/%{name}[.]xml$

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.apache:apache:pom:33)
BuildRequires:  mvn(org.apache:apache:pom:35)
Requires:       javapackages-filesystem
Requires:       mvn(org.apache:apache:pom:23)
Requires:       mvn(org.apache:apache:pom:33)
Requires:       mvn(org.apache:apache:pom:35)

%description
Apache Velocity components inherit these parent POMs. The three releases
retain their own build settings and Apache parent versions.

%prep
%autosetup -c -a 4
cp -p %{SOURCE1} LICENSE

%build
%mvn_compat_version org.apache.velocity:velocity-master:pom:7 7
%mvn_artifact -Dtype=pom %{SOURCE7}
for v in 4 %{version}; do
    %mvn_compat_version "org.apache.velocity:velocity-master:pom:$v" "$v"
    %mvn_artifact -Dtype=pom "velocity-master-velocity-master-$v/pom/pom.xml"
done

%files -f .mfiles
%doc velocity-master-velocity-master-%{version}/README.md
%license LICENSE

%changelog
%autochangelog
