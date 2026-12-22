# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javadoc-parser
Version:        0.3.1
Release:        %autorelease
Summary:        Parser for Java documentation comments
License:        Apache-2.0
URL:            https://github.com/chhorz/javadoc-parser
VCS:            git:https://github.com/chhorz/javadoc-parser.git
#!RemoteAsset:  sha256:f554fe97c7049318859c3fe7de6ebad8f0f00c7aa8364c9a8ba8f02aba616b87
Source0:        https://codeload.github.com/chhorz/javadoc-parser/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
Javadoc Parser extracts descriptions, inline tags and block tags from
Java documentation comments. Modello uses it to generate XDoc files.

%prep
%autosetup
%pom_disable_module javadoc-parser-documentation
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-wrapper-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt

%changelog
%autochangelog
