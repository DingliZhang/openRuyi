# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           serpent
Version:        1.43
Release:        %autorelease
Summary:        Python literal serialization for Java
License:        MIT
URL:            https://github.com/irmen/Serpent
VCS:            git:https://github.com/irmen/Serpent.git
#!RemoteAsset:  sha256:1cdac0ff0de41feb3c6e53e3aaaa5f459f75b76d3501dc07eb1afd474b01357a
Source0:        https://codeload.github.com/irmen/Serpent/tar.gz/refs/tags/serpent-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)

%description
Serpent serializes objects as Python literals. This package provides
the Java reader and writer used by Pyrolite for Pyro remote calls.

%prep
%autosetup -n Serpent-serpent-%{version}
mv java/{pom.xml,src} .
# These goals attach documentation and sources for Maven Central.
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
