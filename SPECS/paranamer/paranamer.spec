# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           paranamer
Version:        2.8.3
Release:        %autorelease
Summary:        Java method and constructor parameter name discovery
License:        BSD-3-Clause
URL:            https://github.com/paul-hammant/paranamer
VCS:            git:https://github.com/paul-hammant/paranamer.git
#!RemoteAsset:  sha256:d78334bfb7a69003aa6f44153ce547de87d4d78d5631e3adc31c14d55ff57118
Source0:        https://codeload.github.com/paul-hammant/%{name}/tar.gz/refs/tags/%{name}-parent-%{version}#/%{name}-parent-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.thoughtworks.qdox:qdox)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
ParaNamer retrieves parameter names for Java methods and constructors
using reflection, annotations, bytecode or generated metadata. It also
supports caching of parameter names for repeated lookups.

%prep
%autosetup -n %{name}-%{name}-parent-%{version}
%pom_disable_module paranamer-ant
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-source-plugin paranamer-core9 paranamer
%pom_remove_plugin :maven-javadoc-plugin paranamer-core9 paranamer
# These executions only copy javadoc archives into the test fixtures.
%pom_remove_plugin :maven-dependency-plugin paranamer-core9 paranamer

# Build the upstream metadata generator in the same reactor. The Java 9
# implementation is copied into the main JAR by the upstream build.
%mvn_package :paranamer-generator __noinstall
%mvn_package :paranamer-maven-plugin __noinstall
%mvn_package :paranamer-core9 __noinstall

chmod a-x LICENSE.txt

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
