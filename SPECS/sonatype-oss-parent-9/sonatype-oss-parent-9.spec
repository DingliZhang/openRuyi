# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           sonatype-oss-parent-9
Version:        9
Release:        %autorelease
Summary:        Sonatype OSS parent POM, version %{version}
License:        Apache-2.0
URL:            https://central.sonatype.com/artifact/org.sonatype.oss/oss-parent
# The upstream source distribution for this version consists of its POM.
#!RemoteAsset:  sha256:fb40265f982548212ff82e362e59732b2187ec6f0d80182885c14ef1f982827a
Source0:        https://maven.aliyun.com/repository/central/org/sonatype/oss/oss-parent/%{version}/oss-parent-%{version}.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
Requires:       javapackages-filesystem

%description
The original Sonatype OSS parent POM supplies Maven build configuration
inherited by released Java projects. This version can be installed alongside
other releases of the same parent.

%prep
%setup -c -T
install -pm 0644 %{SOURCE0} pom.xml
install -pm 0644 %{SOURCE1} LICENSE
%mvn_compat_version org.sonatype.oss:oss-parent %{version}
# This execution rejects Maven 2.1.0 and 2.2.0 for release signing.
%pom_remove_plugin :maven-enforcer-plugin

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
