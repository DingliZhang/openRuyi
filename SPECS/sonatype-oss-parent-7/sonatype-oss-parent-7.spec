# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           sonatype-oss-parent-7
Version:        7
Release:        %autorelease
Summary:        Sonatype OSS parent POM, version %{version}
License:        Apache-2.0
URL:            https://central.sonatype.com/artifact/org.sonatype.oss/oss-parent
VCS:            git:https://github.com/sonatype/oss-parents.git
#!RemoteAsset:  sha256:9bc459f1b2304b21d768a83a2067fab7b3a07b221ea9d7c99b03698bf0e35ecc
Source0:        https://codeload.github.com/sonatype/oss-parents/tar.gz/refs/tags/oss-parent-%{version}#/oss-parent-%{version}.tar.gz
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
%autosetup -n oss-parents-oss-parent-%{version}
install -pm 0644 %{SOURCE1} LICENSE
# This execution rejects Maven 2.1.0 and 2.2.0 for release signing.
%pom_remove_plugin :maven-enforcer-plugin
%mvn_compat_version org.sonatype.oss:oss-parent %{version}

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
