# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           openpdf-core-legacy
Version:        2.4.1
Release:        %autorelease
Summary:        PDF creation and manipulation library for Java
License:        MPL-2.0 OR LGPL-2.1-only
URL:            https://github.com/LibrePDF/OpenPDF
VCS:            git:https://github.com/LibrePDF/OpenPDF.git
#!RemoteAsset:  sha256:71a6d2068c0406555cbc1fee055f6a019d7b68d40fd169505b9ff275056119eb
Source0:        https://codeload.github.com/LibrePDF/OpenPDF/tar.gz/refs/tags/%{version}#/OpenPDF-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=21

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(org.apache.xmlgraphics:fop)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)

%description
OpenPDF provides an API for creating and editing PDF documents,
including support for text layout, tables, images and signatures.

%prep
%autosetup -n OpenPDF-%{version}
# Spring MVC exposes com.lowagie types in the public PDF view API.
%pom_xpath_remove "pom:modules/pom:module[.!='openpdf-core-legacy']"
%pom_xpath_remove '/pom:project/pom:build|/pom:project/pom:profiles'
%pom_xpath_remove "pom:dependency[pom:scope='test']" openpdf-core-legacy
%pom_xpath_remove '/pom:project/pom:build/pom:plugins|/pom:project/pom:profiles' openpdf-core-legacy

%files -f .mfiles
%doc README.md
%license LICENSE.md openpdf-core-legacy/src/main/resources/META-INF/{MPL-2.0.txt,LGPL-2.1.md,LICENSES.md,misc_licenses.txt,APACHE-LICENSE-2.0.txt}

%changelog
%autochangelog
