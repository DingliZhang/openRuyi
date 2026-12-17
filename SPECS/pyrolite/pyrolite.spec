# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           pyrolite
Version:        4.13
Release:        %autorelease
Summary:        Java implementation of the Pyro and Python pickle protocols
License:        MIT
URL:            https://github.com/irmen/Pyrolite
VCS:            git:https://github.com/irmen/Pyrolite.git
#!RemoteAsset:  sha256:805543dc74d0f58f30342c743509c7a7d391a2ef847545b002a44ab0a5be48fe
Source0:        https://codeload.github.com/irmen/Pyrolite/tar.gz/refs/tags/pyrolite-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(net.razorvine:serpent)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Pyrolite provides a Java client for Python Remote Objects and a reader
and writer for the Python pickle data format.

%prep
%autosetup -n Pyrolite-pyrolite-%{version}
mv java/{pom.xml,src} .
# The system compiler supports Java 8 and later language levels.
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 8
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 8
# JAXB left the JDK in Java 11. Pyro uses its Base64 converter.
%pom_add_dep javax.xml.bind:jaxb-api

%files -f .mfiles
%doc README.txt
%license LICENSE

%changelog
%autochangelog
