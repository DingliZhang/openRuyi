# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond integration_tests 0

Name:           sisu-maven-plugin
Version:        1.1.2
Release:        %autorelease
Summary:        Maven plugin for indexing Sisu components
License:        EPL-2.0
URL:            https://eclipse.dev/sisu/
VCS:            git:https://github.com/eclipse-sisu/sisu-project.git
#!RemoteAsset:  sha256:cd0faf165f6b5fcbd7b7c4d91fa4d9da53a7e7075a96a279ecc688896357bdce
Source0:        https://codeload.github.com/eclipse-sisu/sisu-project/tar.gz/refs/tags/releases/%{version}#/sisu-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  org.eclipse.sisu.mojos/pom.xml

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-common-artifact-filters)
BuildRequires:  mvn(org.codehaus.plexus:plexus-build-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:sisu-inject:pom:)
%if %{with integration_tests}
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.plugins:maven-invoker-plugin)
%endif

%description
The Sisu Maven plugin scans compiled classes for qualified components.
It generates the indexes used by the Sisu injector for main and test
classes and can also index project dependencies.

%prep
%autosetup -n sisu-project-releases-%{version}
# The distribution Sisu package builds the parent and both runtime modules.
%pom_xpath_inject pom:parent '<relativePath/>' org.eclipse.sisu.mojos
# Maven supplies the SLF4J binding in the plugin realm. Pulling in a second
# binding also cycles through the bundle plugin and the dependency tree.
%pom_remove_dep org.slf4j:slf4j-nop org.eclipse.sisu.mojos
%if %{without integration_tests}
# The upstream nested Maven build requires the Invoker plugin.
%pom_remove_plugin :maven-invoker-plugin org.eclipse.sisu.mojos
%endif

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
