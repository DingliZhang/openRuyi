# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global revision 79b8477031d3

Name:           nimbus-content-type
Version:        2.3
Release:        %autorelease
Summary:        Java parser and formatter for HTTP content types
License:        Apache-2.0
URL:            https://bitbucket.org/connect2id/nimbus-content-type
VCS:            git:https://bitbucket.org/connect2id/%{name}.git
#!RemoteAsset:  sha256:a163b2d511e92a926dc8175bc0ce2fe9d7d5044de956fd32394c6f84a60590b2
Source0:        https://bitbucket.org/connect2id/%{name}/get/%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Nimbus Content Type represents HTTP media types, subtypes and their
parameters. It parses and formats Content-Type header values.

%prep
%autosetup -n connect2id-%{name}-%{revision}
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :maven-deploy-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :buildnumber-maven-plugin
%pom_xpath_remove pom:manifestEntries/pom:Build-Date
%pom_xpath_set pom:manifestEntries/pom:Build-Number %{revision}
%pom_xpath_remove "pom:dependency[pom:scope='test']"

%files -f .mfiles
%doc README.md
%license COPYRIGHT.txt LICENSE.txt

%changelog
%autochangelog
