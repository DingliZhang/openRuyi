# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-enforcer
Version:        3.7.0
Release:        %autorelease
Summary:        Build environment and dependency rules for Apache Maven
License:        Apache-2.0
URL:            https://maven.apache.org/enforcer/
VCS:            git:https://github.com/apache/maven-enforcer.git
#!RemoteAsset:  sha256:e773a5791b33dd695232898396f7798e255ce89171aabb2accad01808df8ffb5
Source0:        https://codeload.github.com/apache/%{name}/tar.gz/refs/tags/enforcer-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache-extras.beanshell:bsh)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-model-builder)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
The Enforcer API and built-in rules allow Maven builds to verify dependency
graphs, tool versions and other project requirements.

%package plugin
Summary:        Apache Maven Enforcer Plugin

%description plugin
The Enforcer Plugin runs the configured rules during the Maven lifecycle.

%package extension
Summary:        Apache Maven Enforcer Extension
# The extension injects the matching plugin at runtime.
Requires:       %{name}-plugin = %{version}-%{release}

%description extension
The Enforcer Extension applies shared rules without editing project POMs.

%prep
%autosetup -n %{name}-enforcer-%{version}
%pom_remove_plugin :apache-rat-plugin
%mvn_package :maven-enforcer-plugin plugin
%mvn_package :maven-enforcer-extension extension

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%files plugin -f .mfiles-plugin
%license LICENSE NOTICE

%files extension -f .mfiles-extension
%license LICENSE NOTICE

%changelog
%autochangelog
