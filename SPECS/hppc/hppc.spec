# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hppc
Version:        0.13.0
Release:        %autorelease
Summary:        High performance collections for Java primitives
License:        Apache-2.0
URL:            https://github.com/carrotsearch/hppc
VCS:            git:https://github.com/carrotsearch/hppc.git
#!RemoteAsset:  sha256:d5526ed9e84d89dd447a87cbe7359b4d108a552c12df1f4996e20453a252a1af
Source0:        https://codeload.github.com/carrotsearch/hppc/tar.gz/refs/tags/%{version}#/hppc-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(org.antlr:antlr4)
BuildRequires:  mvn(org.antlr:antlr4-maven-plugin)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
HPPC provides Java collections for primitive values and objects. It generates
type-specific lists, sets, maps, stacks and deques from templates to avoid
boxing primitive values.

%prep
%autosetup
%pom_disable_module hppc-benchmarks
%pom_disable_module hppc-examples
# The generator has no JUnit imports in its main sources.
%pom_remove_dep junit:junit hppc-template-processor
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :junit4-maven-plugin hppc
%pom_remove_plugin :maven-assembly-plugin hppc
%pom_remove_plugin :forbiddenapis hppc
%pom_xpath_remove "pom:execution[pom:id='generate-test-sources']" hppc

# Build the upstream template processor in the same reactor as the collections.
%mvn_package :hppc-template-processor __noinstall

sed -i 's/\r$//' CHANGES.txt

%files -f .mfiles
%doc README.txt CHANGES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
