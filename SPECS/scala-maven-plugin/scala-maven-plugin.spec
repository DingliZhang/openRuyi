# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-maven-plugin
Version:        4.9.5
Release:        %autorelease
Summary:        Maven plugin for compiling and running Scala applications
License:        Unlicense
URL:            https://github.com/davidB/scala-maven-plugin
VCS:            git:https://github.com/davidB/scala-maven-plugin.git
#!RemoteAsset:  sha256:a574f46051e94187703bf75d00241a73c6b0672ca531c5d0177a7fc054d4be19
Source0:        https://codeload.github.com/davidB/%{name}/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Use the full scalac build for offline Maven projects.
Patch0:         2000-compile-all-with-scalac.patch
# Use the system Maven Reporting and Invoker APIs.
Patch1:         2001-use-maven-3-apis.patch
# Preserve Maven classpath order when converting paths to files.
Patch2:         2002-preserve-maven-classpath-order.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-exec)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.shared:maven-dependency-tree)
BuildRequires:  mvn(org.apache.maven.shared:maven-invoker)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)

%description
This plugin adds Scala source directories to Maven projects and invokes
the Scala compiler selected by the project. It supports full compilation
with recompileMode=all. Mixed Java and Scala projects also need the Maven
Compiler Plugin to compile their Java sources.

%prep
%autosetup -p1
# Use the system Maven and omit the release announcement template.
rm -rf .mvn/wrapper src/main/resources/announcements
# The incremental compiler builds a Zinc bridge from a source archive.
rm -rf src/main/java/sbt_inc
rm src/main/java/scala_maven/ScalaCompilerLoader.java
%pom_remove_dep org.scala-sbt:zinc_2.13
%pom_xpath_set pom:maven.version.max 4
%pom_change_dep :plexus-utils org.codehaus.plexus:plexus-utils:any
%pom_change_dep :maven-reporting-api org.apache.maven.reporting:maven-reporting-api:any
# The continuous test goal uses Maven Invoker outside the Maven core.
%pom_change_dep :maven-invoker org.apache.maven.shared:maven-invoker:any:compile
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :central-publishing-maven-plugin

%files -f .mfiles
%doc README.md
%license UNLICENSE

%changelog
%autochangelog
