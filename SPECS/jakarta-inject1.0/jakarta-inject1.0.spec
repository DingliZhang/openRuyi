# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           jakarta-inject1.0
Version:        1.0.5
Release:        %autorelease
Summary:        Dependency injection annotations for Java
License:        Apache-2.0
URL:            https://jakarta.ee/specifications/dependency-injection/1.0/
VCS:            git:https://github.com/jakartaee/inject.git
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:2440dceb86ce48f4fc462a3df40df1ecd010329312e8090d9b7bf2fc35bfa9af
Source0:        %{fedora_source}/injection-api.tar.zst/sha512/fbd734c5f652145b14b1d7736de181a1eb113f149e6dc664ad8de87bb306ae0ab534e79f9a65c754ac3c50999a68113474721c7e3e825bdddf5aa66be8fd617a/injection-api.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
%endif

%description
Dependency injection annotations for Java.

%prep
%autosetup -n downstream/injection-api -p1

%pom_remove_parent
%pom_xpath_set pom:project/pom:groupId javax.inject
%pom_xpath_set pom:project/pom:artifactId javax.inject
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :moditect-maven-plugin

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.md

%changelog
%autochangelog
