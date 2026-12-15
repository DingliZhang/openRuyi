# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           felix-parent
Version:        9
Release:        %autorelease
Summary:        Parent POM for Apache Felix projects
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
%global parent_url https://raw.githubusercontent.com/apache/felix-dev/felix-parent-%{version}/pom
#!RemoteAsset:  sha256:cc58db4b51e457e1a692f92074c4c79f060cfcdaa24d1b1ae14c0333da851282
Source0:        %{parent_url}/pom.xml#/%{name}-%{version}.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        %{parent_url}/LICENSE
#!RemoteAsset:  sha256:4ca83c66c26b0b642601d96d0dc105dfb56f7f47cc8e078acab994ab01dc0c77
Source2:        %{parent_url}/NOTICE
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:31)

%description
The Apache Felix parent POM provides shared Maven build settings for
the framework, the launcher and other Felix components.

%prep
%autosetup -c -T
cp -p %{SOURCE0} pom.xml
cp -p %{SOURCE1} %{SOURCE2} .
# Leave site and release plugins to the modules that use them.
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-release-plugin
# Omit upstream distribution checks and the release upload transport.
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-enforcer-plugin']"
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='apache-rat-plugin']"
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='tools-maven-plugin']"
%pom_xpath_remove "pom:build/pom:extensions/pom:extension[pom:artifactId='wagon-ssh']"

# Older Felix plugins and bundles still request parent 7 explicitly.
%mvn_compat_version org.apache.felix:felix-parent "" 7

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
