# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           smallrye-parent
Version:        47
Release:        %autorelease
Summary:        SmallRye Maven build and dependency management parents
License:        Apache-2.0
URL:            https://github.com/smallrye/smallrye-parent
VCS:            git:https://github.com/smallrye/smallrye-parent.git
#!RemoteAsset:  sha256:dd36858f2b875966b9a696e87c37bba8d4c19d3a78b9b6ebf6193d91849abcbf
Source0:        https://codeload.github.com/smallrye/smallrye-parent/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.junit:junit-bom:pom:5.11.4)

%description
The SmallRye build parent defines compiler and test settings shared by
SmallRye projects. The full parent adds dependency management.

%prep
%autosetup
cp -p %{SOURCE1} LICENSE-2.0.txt
# The release archive contains formatted source and has no Git checkout.
# Drop the inherited formatting and revision steps in all JDK profiles.
%pom_remove_plugin :formatter-maven-plugin
%pom_remove_plugin :impsort-maven-plugin
%pom_remove_plugin :buildnumber-maven-plugin
%pom_xpath_remove '//pom:Scm-Revision'
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :versions-maven-plugin
# Distinguish the compiler coordinates from its nested annotation processor
# when the RPM dependency generator reads the plugin configuration.
%pom_xpath_inject "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']" \
    '<groupId>org.apache.maven.plugins</groupId>'

%files -f .mfiles
%doc README.adoc
%license LICENSE-2.0.txt

%changelog
%autochangelog
