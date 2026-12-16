# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jandex
Version:        3.4.0
Release:        %autorelease
Summary:        Java class file indexer and Maven plugin
License:        Apache-2.0
URL:            https://github.com/smallrye/jandex
VCS:            git:https://github.com/smallrye/jandex.git
#!RemoteAsset:  sha256:f6e974dbbc5750436a080283705490c696c3375f56d33ce6896c22254d617df7
Source0:        https://codeload.github.com/smallrye/jandex/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  .,core,maven-plugin

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.smallrye:smallrye-build-parent:pom:)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.jboss.bridger:bridger)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)

%description
Jandex creates compact indexes of Java classes, methods and annotations.
Libraries use these indexes to read metadata without loading classes.
The Maven plugin creates an index during packaging.

%prep
%autosetup
# Build the documented module descriptor directly using the system JDK.
%pom_remove_plugin :moditect-maven-plugin core
%pom_remove_plugin :maven-javadoc-plugin core
%pom_remove_plugin :maven-invoker-plugin maven-plugin

%install -p
javac --release 11 --patch-module org.jboss.jandex=core/target/classes \
    -d module-info core/src/main/module/module-info.java
# Preserve the optimized implementation for runtimes with VarHandle.
javac --release 11 -d java11 core/src/main/java11/org/jboss/jandex/BitTricks.java
jar --update --file core/target/jandex-%{version}.jar -C module-info module-info.class \
    --release 11 -C java11 .

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
