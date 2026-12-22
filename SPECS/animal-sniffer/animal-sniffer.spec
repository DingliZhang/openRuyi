# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           animal-sniffer
Version:        1.30.0
Release:        %autorelease
Summary:        Java API signature checker and build integrations
License:        MIT
URL:            https://www.mojohaus.org/animal-sniffer/
VCS:            git:https://github.com/mojohaus/animal-sniffer.git
#!RemoteAsset:  sha256:141e25fa2a109c3ab3365b4f7d61b59abec4db826fa637d6dc298566ada3a230
Source0:        https://codeload.github.com/mojohaus/animal-sniffer/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.enforcer:enforcer-api)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-common-artifact-filters)
BuildRequires:  mvn(org.codehaus.mojo:mojo-parent:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.ow2.asm:asm)
# The standalone Ant task relocates the system ASM classes into its own package.
Provides:       bundled(objectweb-asm)

%description
Animal Sniffer checks compiled Java code against a selected set of API
signatures. It includes a Maven plugin, an Enforcer rule and Ant tasks.

%package annotations
Summary:        Animal Sniffer API compatibility annotations

%description annotations
Annotations used by Java libraries to mark methods and classes whose API
requirements differ from those of the rest of the library.

%prep
%autosetup -n animal-sniffer-%{version}
# The inherited release checks require online tools and Maven metadata.
%pom_add_plugin org.apache.maven.plugins:maven-enforcer-plugin . \
    '<executions><execution><id>mojo-enforcer-rules</id><phase>none</phase></execution></executions>'
%pom_add_plugin com.diffplug.spotless:spotless-maven-plugin . \
    '<executions><execution><id>spotless-check</id><phase>none</phase></execution></executions>'
%mvn_package :animal-sniffer-annotations annotations

%files -f .mfiles
%doc README.md
%license LICENSE

%files annotations -f .mfiles-annotations
%license LICENSE

%changelog
%autochangelog
