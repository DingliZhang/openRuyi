# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           apache-commons-digester-2
Version:        2.1
Release:        %autorelease
Summary:        Rules-based XML object mapper for Java
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-digester/
VCS:            git:https://github.com/apache/commons-digester.git
#!RemoteAsset:  sha256:c19ddc8c5a5d315bc1a78815f36581cdc45c4b81a627af0a61ca54f12ff7837b
Source0:        https://codeload.github.com/apache/commons-digester/tar.gz/refs/tags/DIGESTER_2_1#/commons-digester-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:17)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Apache Commons Digester creates Java objects from XML using rules that
match elements, set bean properties and call methods as documents are
parsed. Rules may be declared in XML or configured in Java.

%prep
%autosetup -n commons-digester-DIGESTER_2_1
%pom_xpath_set pom:properties/pom:maven.compile.source 8
%pom_xpath_set pom:properties/pom:maven.compile.target 8

# The release already carries LICENSE and NOTICE in META-INF. Omit
# the inherited remote copy and the Javadoc-only Ant task.
%pom_add_plugin org.apache.maven.plugins:maven-remote-resources-plugin . '
    <executions><execution><id>default</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.apache.maven.plugins:maven-antrun-plugin . '
    <executions><execution><id>javadoc.resources</id><phase>none</phase></execution></executions>'

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
