# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           jakarta-annotations
Version:        1.3.5
Release:        %autorelease
Summary:        Common annotation APIs for Java
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://jakarta.ee/specifications/annotations/1.3/
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:9aa3def9d3c7529e9601d7c2b93fe43f376a14419b60f99454ccaf0387f7a740
Source0:        %{fedora_source}/common-annotations-api.tar.zst/sha512/3d97aa7f93515c6e741ebcddc746231990a1996af3ba8a0a88c07c1eb2fba43f3f8abf0c26d3bf79c8d355dcf08eff7ff3a99a5f1ee3cbe5b347f73cd77bf3fe/common-annotations-api.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
%endif

%description
Common annotation APIs for Java.

%prep
%autosetup -n downstream/common-annotations-api -p1

%pom_remove_parent
%pom_disable_module spec
%pom_remove_plugin :maven-javadoc-plugin api
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :findbugs-maven-plugin api
%pom_remove_plugin :spec-version-maven-plugin api
%pom_xpath_set pom:Bundle-Version '${project.version}' api
%pom_xpath_set pom:Bundle-SymbolicName '${project.artifactId}' api
%pom_xpath_set pom:Extension-Name '${extension.name}' api
%pom_xpath_set pom:Implementation-Version '${project.version}' api
%pom_xpath_set pom:Specification-Version '${spec.version}' api
%mvn_alias jakarta.annotation:jakarta.annotation-api javax.annotation:javax.annotation-api

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
