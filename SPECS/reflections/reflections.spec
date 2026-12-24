# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           reflections
Version:        0.10.2
Release:        %autorelease
Summary:        Runtime metadata scanning for Java applications
License:        Apache-2.0
URL:            https://github.com/ronmamo/reflections
VCS:            git:https://github.com/ronmamo/reflections.git
#!RemoteAsset:  sha256:a348502aa47e9e5276223b5cec339d8156d9a9f78d3c077632842868f09fd318
Source0:        https://codeload.github.com/ronmamo/reflections/tar.gz/refs/tags/%{version}#/reflections-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.dom4j:dom4j)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.jboss:jboss-vfs)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Reflections scans Java classes and resources for type hierarchies,
annotations, method signatures and other metadata. It supports file,
JAR, servlet and virtual file system locations.

%prep
%autosetup
# The release tag differs from the published POM only in its snapshot version.
%pom_xpath_set pom:project/pom:version %{version}
%pom_change_dep javax.servlet:servlet-api javax.servlet:javax.servlet-api:any
# Logging providers are selected by the application.
%pom_remove_dep org.slf4j:slf4j-simple

%files -f .mfiles
%doc README.md
%license LICENSE-2.0.txt

%changelog
%autochangelog
