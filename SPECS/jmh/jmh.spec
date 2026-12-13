# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           jmh
Version:        1.37
Release:        %autorelease
Summary:        Java Microbenchmark Harness and benchmark generators
License:        GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://openjdk.org/projects/code-tools/jmh/
VCS:            git:https://github.com/openjdk/jmh.git
#!RemoteAsset:  sha256:d6bc79d4b49c975573f7771c92e2b8ce93117e695a8b937bc9ab70f5d8c14867
Source0:        https://codeload.github.com/openjdk/jmh/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
Patch1000:      1000-explicitly-enable-jmh-annotation-processor.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.sf.jopt-simple:jopt-simple)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
JMH builds and runs JVM benchmarks. This package includes the harness,
the Java annotation processor and the reflection, ASM and bytecode
generators.

%prep
%autosetup -p1
# Build the libraries and compiler tests together. The separate integration
# suite runs timed benchmarks in forked JVMs.
%pom_disable_module jmh-core-it
%pom_disable_module jmh-core-benchmarks
%pom_disable_module jmh-archetypes
%pom_xpath_remove pom:build/pom:extensions jmh-core
%pom_remove_plugin -r :maven-license-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-shade-plugin jmh-generator-bytecode
# Compile the upstream samples with the processor built in this reactor.
%pom_remove_plugin :maven-shade-plugin jmh-samples
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" '
  <annotationProcessors>
    <annotationProcessor>org.openjdk.jmh.generators.BenchmarkProcessor</annotationProcessor>
  </annotationProcessors>' jmh-samples
%mvn_package :jmh-core-ct __noinstall
%mvn_package :jmh-samples __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
