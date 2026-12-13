# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-annotations
Version:        3.0.0
Release:        %autorelease
Summary:        Jakarta Annotations API
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://jakarta.ee/specifications/annotations/
VCS:            git:https://github.com/jakartaee/common-annotations-api.git
#!RemoteAsset:  sha256:d076d0b1990fc63fc7ad09cdad7cde8cd0c3b0c217c029f322b9af7527c2e06b
Source0:        https://codeload.github.com/jakartaee/common-annotations-api/tar.gz/refs/tags/%{version}#/common-annotations-api-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -f api/pom.xml -DskipSBOM

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
Jakarta Annotations defines common metadata for Jakarta EE applications.

# The stage2 Maven toolchain already supplies the javax.annotation API
# under the same unversioned Maven coordinates. Keep its RPM available
# to maven-local and install only the Jakarta namespace alongside it.
%package -n jakarta-annotations-api
Summary:        Common annotations in the jakarta.annotation namespace

%description -n jakarta-annotations-api
Jakarta Annotations for applications and frameworks using Jakarta EE.

%prep
%autosetup -n common-annotations-api-%{version}
%pom_remove_plugin :maven-enforcer-plugin api
%pom_remove_plugin :glassfish-copyright-maven-plugin api
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%pom_remove_plugin :spotbugs-maven-plugin api

%mvn_compat_version jakarta.annotation:jakarta.annotation-api 3 %{version}
%mvn_package jakarta.annotation:jakarta.annotation-api jakarta

%files -n jakarta-annotations-api -f .mfiles-jakarta
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
