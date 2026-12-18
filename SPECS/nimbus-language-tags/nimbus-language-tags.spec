# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global revision 372b274e7db1

Name:           nimbus-language-tags
Version:        1.7
Release:        %autorelease
Summary:        RFC 5646 language tag parser for Java
License:        Apache-2.0
URL:            https://bitbucket.org/connect2id/nimbus-language-tags
VCS:            git:https://bitbucket.org/connect2id/%{name}.git
#!RemoteAsset:  sha256:7328d6067e9f0a14147bf9b80e53f6595b948268f1dc98725b7bb142f4eee645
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
Nimbus Language Tags parses and formats language identifiers according
to RFC 5646, including language, script and region subtags.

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
%doc README.txt
%license COPYRIGHT.txt LICENSE.txt

%changelog
%autochangelog
