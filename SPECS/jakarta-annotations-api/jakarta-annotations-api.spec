# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Required by the initial Maven toolchain.
%bcond bootstrap 1

Name:           jakarta-annotations-api
Version:        3.0.0
Release:        %autorelease
Summary:        Common annotations in the jakarta.annotation namespace
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://jakarta.ee/specifications/annotations/
VCS:            git:https://github.com/jakartaee/common-annotations-api.git
#!RemoteAsset:  sha256:d076d0b1990fc63fc7ad09cdad7cde8cd0c3b0c217c029f322b9af7527c2e06b
Source0:        https://codeload.github.com/jakartaee/common-annotations-api/tar.gz/refs/tags/%{version}#/common-annotations-api-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
%endif

%description
Jakarta Annotations for applications and frameworks using Jakarta EE.

%prep
%autosetup -n common-annotations-api-%{version}
%pom_remove_plugin :maven-enforcer-plugin api
%pom_remove_plugin :glassfish-copyright-maven-plugin api
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%pom_remove_plugin :spotbugs-maven-plugin api
%pom_remove_parent api
%pom_remove_plugin :spec-version-maven-plugin api
%pom_xpath_set pom:Bundle-Version '${project.version}' api
%pom_xpath_set pom:Bundle-SymbolicName '${project.artifactId}' api
%pom_xpath_set pom:Extension-Name '${extension.name}' api
%pom_xpath_set pom:Implementation-Version '${project.version}' api
%pom_xpath_set pom:Specification-Version '${spec.version}' api
%mvn_compat_version jakarta.annotation:jakarta.annotation-api 3 %{version}

%build
%mvn_build -j -f -- -f api/pom.xml -DskipSBOM

%install
%mvn_install

%files -f .mfiles
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
