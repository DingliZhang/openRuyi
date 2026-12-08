# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           apache-commons-jxpath
Version:        1.4.0
Release:        %autorelease
Summary:        XPath expressions for Java object graphs
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-jxpath/
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:b62b116060555a4ad55092f9997f1745e2884142bd1f4c6aebd9372d69ceb19e
Source0:        %{fedora_source}/commons-jxpath.tar.zst/sha512/2e0a9dc9c37bd12f9c949ede02c871711e92919e13cc55b0f473b16c2353641b0186fcdc579cb6544c75e10e0f28bdd324b6ff84fc4c5ee642ab2a84902c282b/commons-jxpath.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(jdom:jdom)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
%endif

%description
XPath expressions for Java object graphs.

%prep
%autosetup -n downstream/commons-jxpath -p1

# Servlet tests require a container and are outside this build root.
%pom_remove_dep com.mockrunner:
%pom_remove_dep :servlet-api
%pom_remove_dep :jsp-api
rm -r src/test/java/org/apache/commons/jxpath/servlet

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
