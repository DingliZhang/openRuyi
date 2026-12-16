# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-jr
Version:        2.21.2
Release:        %autorelease
Summary:        Lightweight JSON object binding for Jackson
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-jr
VCS:            git:https://github.com/FasterXML/jackson-jr.git
#!RemoteAsset:  sha256:a117c8db7da5dc4089975ecd222c87c5387b429d3facebc87275746f5d27029f
Source0:        https://codeload.github.com/FasterXML/jackson-jr/tar.gz/refs/tags/jackson-jr-parent-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Jackson Jr maps Java objects to JSON using the Jackson streaming library.
It supplies the lightweight object mapper used by code generators.

%prep
%autosetup -n jackson-jr-jackson-jr-parent-%{version}
%pom_xpath_remove "pom:modules/pom:module[.!='jr-objects' and .!='jr-stree']"
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin jr-objects
%pom_remove_plugin :cyclonedx-maven-plugin jr-objects jr-stree
%pom_remove_plugin :moditect-maven-plugin jr-objects jr-stree
%pom_remove_plugin :gradle-module-metadata-maven-plugin jr-objects jr-stree

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
