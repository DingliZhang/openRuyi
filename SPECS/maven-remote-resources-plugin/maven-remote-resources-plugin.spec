# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-remote-resources-plugin
Version:        3.3.0
Release:        %autorelease
Summary:        Maven plugin for sharing resource bundles
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-remote-resources-plugin/
VCS:            git:https://github.com/apache/maven-remote-resources-plugin.git
#!RemoteAsset:  sha256:26a4e8f8118e641efdf285864c1ea5d6d7dca1b18f4dd36a033a78c168b2950e
Source0:        https://archive.apache.org/dist/maven/plugins/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven:maven-resolver-provider)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  unzip
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven.shared:maven-common-artifact-filters)
BuildRequires:  mvn(org.apache.maven.shared:maven-filtering)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-model-builder)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-resources)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)

%description
The Maven Remote Resources Plugin packages and consumes resource bundles
containing shared files such as Apache licenses and notices.

%prep
%autosetup
%pom_remove_plugin :maven-dependency-plugin

install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
