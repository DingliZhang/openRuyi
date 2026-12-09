# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-reporting-impl
Version:        3.2.0
Release:        %autorelease
Summary:        Implementations of report generation for Maven plugins
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-reporting-impl/
VCS:            git:https://github.com/apache/maven-reporting-impl.git
#!RemoteAsset:  sha256:f6513b8e90e051504f44029e723fa0fe6bdce26b9b5cbb4d7f4bd36606c5b3ae
Source0:        https://archive.apache.org/dist/maven/reporting/%{name}-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.maven.doxia:doxia-core)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-decoration-model)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-integration-tools)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-site-renderer)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:34)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)

%description
This library provides base classes for Maven plugins that generate reports
and render them through Apache Doxia.

%prep
%autosetup
# The integration tests start separate Maven builds.
%pom_remove_plugin :maven-invoker-plugin
%pom_remove_plugin :clirr-maven-plugin

%build
%mvn_build -j -f -- -Dmaven.compiler.source=8 -Dmaven.compiler.target=8

%install
%mvn_install

%check
jar tf target/%{name}-%{version}.jar > jar-contents
grep -Fx 'org/apache/maven/reporting/AbstractMavenReport.class' jar-contents

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
