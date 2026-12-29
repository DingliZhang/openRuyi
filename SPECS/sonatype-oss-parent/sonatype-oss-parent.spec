# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           sonatype-oss-parent
Version:        9
Release:        %autorelease
Summary:        Parent POMs for projects using the Sonatype OSS repository
License:        Apache-2.0
URL:            https://central.sonatype.com/artifact/org.sonatype.oss/oss-parent
VCS:            git:https://github.com/sonatype/oss-parents.git
#!RemoteAsset:  sha256:fb40265f982548212ff82e362e59732b2187ec6f0d80182885c14ef1f982827a
Source0:        https://maven.aliyun.com/repository/central/org/sonatype/oss/oss-parent/%{version}/oss-parent-%{version}.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
#!RemoteAsset:  sha256:9bc459f1b2304b21d768a83a2067fab7b3a07b221ea9d7c99b03698bf0e35ecc
Source7:        https://codeload.github.com/sonatype/oss-parents/tar.gz/refs/tags/oss-parent-7#/oss-parent-7.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Guava needs this package before the system Maven build is available.
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif

%description
These parent POMs supply build and release settings inherited by Java
projects published through Sonatype OSS. Each POM is installed under
its original Maven version.

%prep
%autosetup -c -T -a 7
mv oss-parents-oss-parent-7 7
install -Dpm 0644 %{SOURCE0} %{version}/pom.xml
install -pm 0644 %{SOURCE1} LICENSE
# Both versions enforce obsolete Maven restrictions for release signing.
%pom_remove_plugin :maven-enforcer-plugin 7 %{version}

%build
%mvn_compat_version org.sonatype.oss:oss-parent:pom:7 7
%mvn_compat_version org.sonatype.oss:oss-parent:pom:%{version} "" %{version}
%mvn_artifact -Dtype=pom 7/pom.xml
%mvn_artifact -Dtype=pom %{version}/pom.xml

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
