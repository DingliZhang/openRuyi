# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jmdns
Version:        3.6.5
Release:        %autorelease
Summary:        Multicast DNS service discovery for Java
License:        Apache-2.0
URL:            https://jmdns.org/
VCS:            git:https://github.com/jmdns/jmdns.git
#!RemoteAsset:  sha256:d8e7b6d6e6c1a9ebd000624afe01a56b9dc46751b63fee3d4fc016988af28f80
Source0:        https://codeload.github.com/jmdns/jmdns/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# Multicast tests rely on network interfaces and thread scheduling.
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
JmDNS lets Java applications register, discover and resolve services on
a local network using multicast DNS and DNS service discovery.

%prep
%autosetup
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:executions"

chmod a-x README.md

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE.txt

%changelog
%autochangelog
