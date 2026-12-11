# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global __maven_requires %{_bindir}/true
%global __maven_requires_opts %{nil}

Name:           apache-parent-33
Version:        33
Release:        %autorelease
Summary:        Apache Software Foundation Maven parent POM version 33
License:        Apache-2.0
URL:            https://maven.apache.org/pom/asf/
VCS:            git:https://github.com/apache/maven-apache-parent.git
#!RemoteAsset:  sha256:ebd354ed166c9d53cf7627847f817576f7ea5f5cf90da0424f4eb3f748cbf537
Source0:        https://codeload.github.com/apache/maven-apache-parent/tar.gz/refs/tags/apache-%{version}#/apache-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
# Use the distribution build instead of Apache release checks.
Patch2000:      2000-keep-offline-build-independent-of-staging-plugins.patch
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
Requires:       javapackages-filesystem

%description
This Maven parent POM defines common build configuration for Apache Software
Foundation projects. Version 33 is used by the Apache Velocity toolchain.

%prep
%autosetup -n maven-apache-parent-apache-%{version} -p1
cp -p %{SOURCE1} LICENSE

%build
%mvn_compat_version org.apache:apache %{version}
%mvn_artifact -Dtype=pom pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
