# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Required by the initial Maven toolchain.
%bcond bootstrap 1

%global jakarta_version 3.0.0

Name:           jakarta-annotations
Version:        1.3.5
Release:        %autorelease
Summary:        Common annotation APIs for Java
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://jakarta.ee/specifications/annotations/
VCS:            git:https://github.com/jakartaee/common-annotations-api.git
#!RemoteAsset:  sha256:fbb00059662432e2af31e63abe02cb52be35dbca7befbe32626ae5cd58f289ff
Source0:        https://codeload.github.com/jakartaee/common-annotations-api/tar.gz/refs/tags/%{version}#/common-annotations-api-%{version}.tar.gz
#!RemoteAsset:  sha256:d076d0b1990fc63fc7ad09cdad7cde8cd0c3b0c217c029f322b9af7527c2e06b
Source1:        https://codeload.github.com/jakartaee/common-annotations-api/tar.gz/refs/tags/%{jakarta_version}#/common-annotations-api-%{jakarta_version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
%endif

%description
Common annotations in the javax.annotation namespace used by the Maven
toolchain and Java EE applications.

%global javax_version %{version}

%package -n jakarta-annotations-api
Version:        %{jakarta_version}
Summary:        Common annotations in the jakarta.annotation namespace

%description -n jakarta-annotations-api
Jakarta Annotations for applications and frameworks using Jakarta EE.

%prep
%autosetup -n common-annotations-api-%{javax_version} -a 1
mv common-annotations-api-%{jakarta_version} jakarta

# Preserve the original location of the license files in the javax jar.
%pom_xpath_remove "pom:resource/pom:targetPath[.='META-INF']" api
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
%pom_xpath_inject '/pom:project/pom:modules' '<module>jakarta/api</module>'
%pom_remove_plugin :maven-enforcer-plugin jakarta/api
%pom_remove_plugin :glassfish-copyright-maven-plugin jakarta/api
%pom_remove_plugin :maven-source-plugin jakarta/api
%pom_remove_plugin :maven-javadoc-plugin jakarta/api
%pom_remove_plugin :spotbugs-maven-plugin jakarta/api
%pom_remove_parent jakarta/api
%pom_remove_plugin :spec-version-maven-plugin jakarta/api
%pom_xpath_set pom:Bundle-Version '${project.version}' jakarta/api
%pom_xpath_set pom:Bundle-SymbolicName '${project.artifactId}' jakarta/api
%pom_xpath_set pom:Extension-Name '${extension.name}' jakarta/api
%pom_xpath_set pom:Implementation-Version '${project.version}' jakarta/api
%pom_xpath_set pom:Specification-Version '${spec.version}' jakarta/api

# Keep the toolchain's javax API as the unversioned artifact. The same
# Maven coordinate denotes a different Java module and package in 3.x.
%mvn_alias jakarta.annotation:jakarta.annotation-api:*::%{javax_version} javax.annotation:javax.annotation-api
%mvn_compat_version jakarta.annotation:jakarta.annotation-api:*::%{jakarta_version} 3 %{jakarta_version}
%mvn_package jakarta.annotation:jakarta.annotation-api:*::%{jakarta_version} jakarta

%build
%mvn_build -j -f -- -DskipSBOM

%install
%mvn_install

%files -f .mfiles
%license LICENSE.md NOTICE.md

%files -n jakarta-annotations-api -f .mfiles-jakarta
%license jakarta/LICENSE.md jakarta/NOTICE.md

%changelog
%autochangelog
