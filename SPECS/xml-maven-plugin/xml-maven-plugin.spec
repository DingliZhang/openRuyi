# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           xml-maven-plugin
Version:        1.4.1
Release:        %autorelease
Summary:        Maven plugin for XML validation and transformation
License:        Apache-2.0
URL:            https://www.mojohaus.org/xml-maven-plugin/
VCS:            git:https://github.com/mojohaus/xml-maven-plugin.git
#!RemoteAsset:  sha256:8721235f5dfa2d5351b565cbb86a2aa07851821493dd3e6af450105d10393a1a
Source0:        https://codeload.github.com/mojohaus/xml-maven-plugin/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.codehaus.mojo:mojo-parent:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-io)
BuildRequires:  mvn(org.codehaus.plexus:plexus-resources)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(xml-resolver:xml-resolver)

%description
This plugin validates XML documents against schemas, transforms them with
XSLT stylesheets and resolves external resources through XML catalogs.

%prep
%autosetup -n xml-maven-plugin-%{version}

# Skip the parent release checks and formatter during offline packaging.
%pom_add_plugin org.apache.maven.plugins:maven-enforcer-plugin . \
    '<executions><execution><id>mojo-enforcer-rules</id><phase>none</phase></execution></executions>'
%pom_add_plugin com.diffplug.spotless:spotless-maven-plugin . '
  <executions><execution><id>spotless-check</id><phase>none</phase></execution></executions>'

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
