# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-jq
Version:        1.6.5
Release:        %autorelease
Summary:        jq query language for Jackson JSON trees
License:        Apache-2.0
URL:            https://github.com/eiiches/jackson-jq
VCS:            git:https://github.com/eiiches/jackson-jq.git
#!RemoteAsset:  sha256:25a968515281fad3652a56ba60e57d7019ef1851105635240e561281f01bbc2a
Source0:        https://codeload.github.com/eiiches/jackson-jq/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  jackson-jq
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.auto.service:auto-service)
BuildRequires:  mvn(com.google.auto.service:auto-service-annotations)
BuildRequires:  mvn(io.smallrye:jandex-maven-plugin)
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:javacc-maven-plugin)
BuildRequires:  mvn(org.jruby.joni:joni)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.13.4)

%description
Jackson jq evaluates jq queries against JSON nodes. The JavaCC parser
and Joni regular expressions support the query language used by Druid.

%prep
%autosetup -n jackson-jq-%{version}

%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

# BuiltinFunctionLoader discovers the jq operators via ServiceLoader.
# Generate their descriptors with the packaged AutoService processor.
%pom_xpath_inject 'pom:annotationProcessorPaths/..' '<proc>full</proc>'

%files -f .mfiles
%doc README.md
%license COPYING

%changelog
%autochangelog
