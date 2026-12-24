# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           argparse4j
Version:        0.9.0
Release:        %autorelease
Summary:        Command line argument parser for Java
License:        MIT
URL:            https://argparse4j.github.io/
VCS:            git:https://github.com/argparse4j/argparse4j.git
#!RemoteAsset:  sha256:660f371bc3122e1c320ed5354e1e93ec3d28a72a9d57712669fe0d85cfbfa9b2
Source0:        https://codeload.github.com/argparse4j/argparse4j/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)

%description
Argparse4j parses command line arguments using a Java API modelled on
Python's argparse. It supports subcommands, type conversion, help text
and localized error messages.

%prep
%autosetup -n %{name}-%{name}-%{version}
# The only extension is a Hadoop adapter. Kafka's protocol generator
# needs the parser before Hadoop can be built.
%pom_disable_module extensions
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin -r :nexus-staging-maven-plugin
%pom_remove_plugin -r :maven-gpg-plugin
%pom_remove_plugin :maven-source-plugin main
%pom_remove_plugin :maven-javadoc-plugin main
%pom_remove_plugin :japicmp-maven-plugin main

%files -f .mfiles
%doc README.rst NEWS
%license LICENSE.txt

%changelog
%autochangelog
