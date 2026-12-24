# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Each component declares the plugins needed for its own build.
%global __requires_exclude_from ^%{_datadir}/maven-metadata/%{name}(-base)?[.]xml$

Name:           jackson3-bom
Version:        3.3.1
Release:        %autorelease
Summary:        Maven dependency management for Jackson 3
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-bom
VCS:            git:https://github.com/FasterXML/jackson-bom.git
#!RemoteAsset:  sha256:ba4b88d642c6b73b845b909fee45f6f8f7653b23fc5604216f5d1b1fd97ff9e0
Source0:        https://codeload.github.com/FasterXML/jackson-bom/tar.gz/refs/tags/jackson-bom-%{version}#/jackson-bom-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml:oss-parent:pom:)
BuildRequires:  mvn(org.junit:junit-bom:pom:6.0.0)
Requires:       javapackages-filesystem
Requires:       mvn(com.fasterxml:oss-parent:pom:)

%description
The Jackson 3 bill of materials provides dependency management for
applications that use the tools.jackson family of libraries.

%package base
Summary:        Maven parent for Jackson 3 components
Requires:       %{name} = %{version}-%{release}
Requires:       mvn(org.junit:junit-bom:pom:6.0.0)

%description base
The Jackson base POM provides common configuration and build settings
for Jackson 3 components.

%prep
%autosetup -n jackson-bom-jackson-bom-%{version}
# The distribution build does not deploy to the Central Portal.
%pom_xpath_remove "pom:plugin[pom:artifactId='central-publishing-maven-plugin']" . base
# Drop the inherited coverage executions.
%pom_remove_plugin :jacoco-maven-plugin base
# Resolve the JUnit 6 import with the system BOM.
%pom_xpath_set "pom:dependency[pom:artifactId='junit-bom']/pom:version" 6.0.0 base

%build
%mvn_package tools.jackson:jackson-base base
%mvn_artifact -Dtype=pom pom.xml
%mvn_artifact -Dtype=pom base/pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE

%files base -f .mfiles-base
%license LICENSE

%changelog
%autochangelog
