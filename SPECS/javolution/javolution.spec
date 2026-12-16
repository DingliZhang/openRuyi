# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javolution
Version:        5.5.1
Release:        %autorelease
Summary:        Java library for real-time and embedded systems
License:        BSD-2-Clause
URL:            https://javolution.org/
VCS:            git:https://github.com/javolution/javolution.git
# Fedora's export of the Kenai SVN tree excludes the bundled Colapi JAR.
# The source files match the May 2010 fix for Struct.size() in the SVN mirror.
# https://github.com/hoijui/Javolution/commit/34069d32ff74a5e62125e5617726e43ff54d8f06
#!RemoteAsset:  sha256:ecd080de77b7c0788a4529d7735cc143c77f87fc0faaa6c4b5fa453b9e4eb7c0
Source0:        https://src.fedoraproject.org/repo/pkgs/rpms/%{name}/%{name}-%{version}-src-svn.tar.gz/md5/29e0372b9b77c5125742d3bf29d62c98/%{name}-%{version}-src-svn.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Compile the Java SE templates with modern javac.
Patch0:         2000-build-generic-templates-with-modern-javac.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  ant
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Javolution provides collections, text formatting and XML serialization
for Java applications with real-time requirements.

%prep
%setup -q
sed -i 's/\r$//' LICENSE.txt src/main/java/_templates/javolution/{util/FastCollection,xml/XMLBinding}.java
%autopatch -p1
%pom_remove_dep junit:junit
%pom_remove_plugin javolution:colapi
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-compiler-plugin
%pom_remove_plugin :maven-antrun-plugin
%pom_xpath_remove pom:build/pom:extensions
%pom_xpath_remove pom:prerequisites
%pom_xpath_remove pom:reporting
%pom_xpath_remove pom:pluginRepositories
# Newer Bnd versions apply the old !* rule to every compiled class.
%pom_xpath_remove pom:Private-Package
%pom_xpath_inject pom:build '<sourceDirectory>target/generated-sources/java</sourceDirectory>'

%build -p
# Use the upstream Ant target to generate generic Java classes from templates.
ant maven

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
