# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-reporting-impl
Version:        3.2.0
Release:        %autorelease
Summary:        Base classes for Maven reports
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-reporting-impl/
VCS:            git:https://github.com/apache/maven-reporting-impl.git
#!RemoteAsset:  sha256:f6513b8e90e051504f44029e723fa0fe6bdce26b9b5cbb4d7f4bd36606c5b3ae
Source0:        https://archive.apache.org/dist/maven/reporting/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DjavaVersion=8

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-core)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-decoration-model)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-integration-tools)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-site-renderer)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:34)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)

%description
Maven Reporting Implementation provides the abstract report classes for
generating a Maven site and invoking individual reports directly.

%prep
%autosetup
%pom_remove_plugin :maven-invoker-plugin

sed -i 's/\r$//' README.md

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
