# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-archetype
Version:        3.4.1
Release:        %autorelease
Summary:        Maven plugin and packaging support for project templates
License:        Apache-2.0
URL:            https://github.com/apache/maven-archetype
VCS:            git:https://github.com/apache/maven-archetype.git
#!RemoteAsset:  sha256:ffd72d520c31f6ce2d58c3a3f85f8a8e7c1031af330594837221a8780ad0c443
Source0:        https://codeload.github.com/apache/maven-archetype/tar.gz/refs/tags/maven-archetype-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.groovy:groovy)
BuildRequires:  mvn(org.apache.groovy:groovy-bom:pom:)
BuildRequires:  mvn(org.apache.groovy:groovy-json)
BuildRequires:  mvn(org.apache.groovy:groovy-templates)
BuildRequires:  mvn(org.apache.groovy:groovy-xml)
BuildRequires:  mvn(org.apache.groovy:groovy-yaml)
BuildRequires:  mvn(org.apache.ivy:ivy)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-invoker)
BuildRequires:  mvn(org.apache.maven.shared:maven-script-interpreter)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:45)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.apache.maven:maven-settings-builder)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interactivity-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-velocity)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.jdom:jdom2)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Maven Archetype defines the descriptors, catalog and packaging extension
for reusable project templates. Its plugin generates new Maven projects
from these templates.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_plugin -r :apache-rat-plugin
# The annotations generate the plugin descriptor at build time. Keeping
# them on the plugin runtime classpath breaks offline archetype creation.
%pom_xpath_inject 'pom:dependency[pom:artifactId="maven-plugin-annotations"]' \
    '<scope>provided</scope>' maven-archetype-plugin
# Antrun only builds fixtures for the integration tests.
%pom_remove_plugin :maven-antrun-plugin archetype-common

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE.txt

%changelog
%autochangelog
