# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           fastinfoset
Version:        2.1.2
Release:        %autorelease
Summary:        Binary encoding of the XML Information Set
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/jaxb-fi
VCS:            git:https://github.com/eclipse-ee4j/jaxb-fi.git
#!RemoteAsset:  sha256:51dc0725da110d5b1a07e71f0d4552171cfb3dbbeef39d61f97800b2d61ad591
Source0:        https://codeload.github.com/eclipse-ee4j/jaxb-fi/tar.gz/refs/tags/%{version}#/jaxb-fi-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :FastInfoset
BuildOption(build):  -am

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)

%description
Fast Infoset encodes and decodes XML information sets in a compact
binary representation. It provides SAX, DOM and StAX interfaces.

%prep
%autosetup -n jaxb-fi-%{version}
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :buildnumber-maven-plugin
%pom_remove_plugin :glassfish-copyright-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-dependency-plugin
%pom_xpath_remove pom:Implementation-Build-Id

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE.md

%changelog
%autochangelog
