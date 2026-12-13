# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The site ITs need plugins which themselves use the reporting implementation.
%bcond integration_tests 0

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
BuildOption(build):  -j -- -DjavaVersion=8

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(junit-addons:junit-addons)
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
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
%if %{with integration_tests}
BuildRequires:  mvn(org.apache.maven.plugins:maven-install-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-invoker-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-project-info-reports-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-site-plugin)
%endif

%description
Maven Reporting Implementation provides the abstract report classes for
generating a Maven site and invoking individual reports directly.

%prep
%autosetup
%if %{without integration_tests}
%pom_remove_plugin :maven-invoker-plugin
%endif

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
