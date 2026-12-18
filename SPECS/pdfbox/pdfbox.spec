# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           pdfbox
Version:        3.0.8
Release:        %autorelease
Summary:        Apache PDF and font processing libraries and tools
License:        Apache-2.0
URL:            https://pdfbox.apache.org/
VCS:            git:https://github.com/apache/pdfbox.git
#!RemoteAsset:  sha256:8ce71e5082466ea2705356c4196ab8f52b5ea28e4ee873b46ad66f3119f23c30
Source0:        https://codeload.github.com/apache/pdfbox/tar.gz/refs/tags/%{version}#/pdfbox-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(info.picocli:picocli)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)

%description
Apache PDFBox reads, creates and edits PDF documents. It provides
the FontBox font library, XMP metadata and preflight support, PDF
debugging tools and command-line utilities.

%prep
%autosetup -n pdfbox-%{version}
# Build the libraries and tools without the shaded standalone distributions.
%pom_xpath_remove "pom:modules/pom:module[.='app' or .='preflight-app' or .='debugger-app' or .='examples']"
%pom_xpath_remove '/pom:project/pom:parent' parent
%pom_xpath_remove -r "pom:build/pom:plugins/pom:plugin[pom:artifactId!='maven-bundle-plugin']"
%pom_xpath_remove -r '/pom:project/pom:build/pom:pluginManagement|/pom:project/pom:profiles'
%pom_xpath_remove -r "pom:dependency[pom:scope='test']"
# Supply the notices normally copied by the Apache parent resource plugin.
mkdir -p pdfbox/src/main/resources/META-INF
cp -p LICENSE.txt NOTICE.txt pdfbox/src/main/resources/META-INF/
sed -i '/META-INF=target\/maven-shared-archive-resources\/META-INF,/d' pdfbox/pom.xml
%mvn_package :pdfbox-reactor __noinstall

%files -f .mfiles
%doc README.md RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
