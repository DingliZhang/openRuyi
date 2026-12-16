# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-jxr-plugin
Version:        3.3.2
Release:        %autorelease
Summary:        Java source cross-reference generator for Maven
License:        Apache-2.0
URL:            https://maven.apache.org/jxr/
VCS:            git:https://github.com/apache/maven-jxr.git
#!RemoteAsset:  sha256:916f0061628d678e6109c348b9a42727f554e35b510095c18813772415268ed0
Source0:        https://maven.aliyun.com/repository/central/org/apache/maven/jxr/jxr/%{version}/jxr-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-impl)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-provider-api)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:41)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus-java)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The Maven JXR library turns Java source files into cross-referenced
HTML. Its Maven plugin adds the generated pages to a project site.

%prep
%autosetup -n jxr-%{version}

# The Velocity 2 engine retains JXR's template and context API.
%pom_change_dep org.apache.velocity:velocity org.apache.velocity:velocity-engine-core:any maven-jxr

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
