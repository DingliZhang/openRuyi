# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-toolchains-plugin
Version:        3.2.0
Release:        %autorelease
Summary:        Maven plugin for discovering and selecting JDK toolchains
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-toolchains-plugin/
VCS:            git:https://github.com/apache/%{name}.git
#!RemoteAsset:  sha256:95a3b27326c7105b298896688d3c7e34959efee512b3c8a4548af8610cff5c8b
Source0:        https://codeload.github.com/apache/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The Toolchains Plugin selects a JDK for other Maven plugins independently
of the Java runtime used to start Maven.

%prep
%autosetup -n %{name}-%{name}-%{version}
install -pm 0644 %{SOURCE1} LICENSE

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
