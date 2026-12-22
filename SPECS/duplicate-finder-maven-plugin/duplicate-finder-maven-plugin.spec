# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           duplicate-finder-maven-plugin
Version:        2.0.1
Release:        %autorelease
Summary:        Maven plugin for detecting duplicate classes and resources
License:        Apache-2.0
URL:            https://github.com/basepom/duplicate-finder-maven-plugin
VCS:            git:https://github.com/basepom/duplicate-finder-maven-plugin.git
#!RemoteAsset:  sha256:318c051f33d49f98c21a8ba1909569de15bcacb5d053318dd99b83bcf4414ee0
Source0:        https://codeload.github.com/basepom/duplicate-finder-maven-plugin/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -P-basepom.invoker-integration-testing

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.staxmate:staxmate)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.basepom:basepom-oss:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
Duplicate Finder checks a project's compile, runtime and test class paths
for resources and classes supplied by more than one artifact.

%prep
%autosetup -n %{name}-%{name}-%{version}
# Merge the extra descriptor execution with the Maven plugin lifecycle.
%pom_xpath_set "pom:execution/pom:id[text()='mojo-descriptor']" default-descriptor
%pom_change_dep net.jcip:jcip-annotations com.github.stephenc.jcip:jcip-annotations
%pom_change_dep org.codehaus.woodstox:woodstox-core-asl com.fasterxml.woodstox:woodstox-core
# Only the Invoker verification scripts import the Groovy ITools helper.
# The Java unit tests use Maven's normal test lifecycle.
%pom_remove_plugin :maven-invoker-plugin
%pom_remove_plugin :gmavenplus-plugin
%pom_remove_dep org.apache.groovy:groovy
%pom_remove_dep org.apache.groovy:groovy-xml
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :license-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
