# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           handy-uri-templates
Version:        2.1.8
Release:        %autorelease
Summary:        RFC 6570 URI template implementation for Java
License:        Apache-2.0
URL:            https://github.com/damnhandy/Handy-URI-Templates
VCS:            git:https://github.com/damnhandy/Handy-URI-Templates.git
#!RemoteAsset:  sha256:b8d0e1cf7000216fe231d0382f7087b5108ba8528f718c0fd40acecfdaa2623a
Source0:        https://codeload.github.com/damnhandy/Handy-URI-Templates/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)

%description
Handy URI Templates expands URI templates and matches variable values
in paths and query strings.

%prep
%autosetup -n Handy-URI-Templates-%{version}
# Build the OSGi bundle without the website deployment extensions.
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :git-commit-id-plugin
%pom_remove_plugin :wrapper-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :exec-maven-plugin
%pom_remove_plugin :spotbugs-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
