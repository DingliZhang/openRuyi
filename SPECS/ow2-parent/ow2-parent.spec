# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Required by the initial Maven toolchain.
%bcond bootstrap 1

Name:           ow2-parent
Version:        3.0.0
Release:        %autorelease
Summary:        Common Maven parent POM for OW2 projects
License:        Apache-2.0
URL:            https://gitlab.ow2.org/ow2-lifecycle/ow2-parent-pom
VCS:            git:https://gitlab.ow2.org/ow2-lifecycle/ow2-parent-pom.git
#!RemoteAsset:  sha256:7fe8aa329942380a7504b489ef738262b8c2fcbd0d6903e6b91543b43d22b858
Source0:        https://maven.aliyun.com/repository/central/org/ow2/ow2/%{version}/ow2-%{version}.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif

%description
This parent POM provides inherited Maven settings for OW2 projects,
including ASM and its bill of materials.

%prep
%autosetup -c -T
install -pm 0644 %{SOURCE0} pom.xml
install -pm 0644 %{SOURCE1} LICENSE
# The release build pins a single Maven distribution in the enforcer rules.
%pom_remove_plugin :maven-enforcer-plugin
# The validate phase checks for newer plugin versions on remote repositories.
%pom_remove_plugin :versions-maven-plugin

%build
%mvn_artifact -Dtype=pom pom.xml

%install
%mvn_install

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
