# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           fastinfoset
Version:        1.2.18
Release:        %autorelease
Summary:        Binary encoding of the XML Information Set
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/jaxb-fi
VCS:            git:https://github.com/eclipse-ee4j/jaxb-fi.git
#!RemoteAsset:  sha256:b049e904ab37c2ec63b83be92a8e015d9178b9b1cb306da297d06d107d8946e1
Source0:        https://codeload.github.com/eclipse-ee4j/jaxb-fi/tar.gz/refs/tags/%{version}#/jaxb-fi-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  code/pom.xml
BuildOption(build):  -pl
BuildOption(build):  :FastInfosetRoundTripTests
BuildOption(build):  -am

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)

%description
Fast Infoset encodes and decodes XML information sets in a compact
binary representation. It provides SAX, DOM and StAX interfaces.

%prep
%autosetup -n jaxb-fi-%{version}
%pom_remove_plugin :buildnumber-maven-plugin code
%pom_remove_plugin :glassfish-copyright-maven-plugin code
%pom_remove_plugin :maven-source-plugin code
%pom_remove_plugin :spotbugs-maven-plugin code
%pom_xpath_remove pom:Implementation-Build-Id code
%mvn_package :FastInfosetRoundTripTests __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE.md

%changelog
%autochangelog
