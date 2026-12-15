# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jboss-parent
Version:        52
Release:        %autorelease
Summary:        Shared parent POM for JBoss projects
License:        Apache-2.0
URL:            https://github.com/jboss/jboss-parent-pom
VCS:            git:https://github.com/jboss/jboss-parent-pom.git
#!RemoteAsset:  sha256:d19c94eae3756914319c3fa9f1e5e748f752f84a474a0873eb030906936616b9
Source0:        https://codeload.github.com/jboss/jboss-parent-pom/tar.gz/refs/tags/%{name}-%{version}#/%{name}-pom-%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)

%description
The JBoss parent POM provides shared Maven plugin settings, build profiles
and release conventions for projects in the JBoss organization.

%prep
%autosetup -n %{name}-pom-%{name}-%{version}
cp -p %{SOURCE1} LICENSE-2.0.txt
# Source archives have no SCM checkout. Omit the revision header and the
# source attachment intended for Maven Central.
%pom_xpath_remove 'pom:build/pom:plugins/pom:plugin[pom:artifactId="buildnumber-maven-plugin" or pom:artifactId="maven-source-plugin"]'
%pom_xpath_remove '//pom:Scm-Revision'

%build
%mvn_artifact -Dtype=pom pom.xml

%files -f .mfiles
%doc README.adoc
%license LICENSE-2.0.txt

%changelog
%autochangelog
