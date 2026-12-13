# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           joda-convert
Version:        2.2.3
Release:        %autorelease
Summary:        Conversion between Java objects and strings
License:        Apache-2.0
URL:            https://www.joda.org/joda-convert/
VCS:            git:https://github.com/JodaOrg/joda-convert.git
#!RemoteAsset:  sha256:bc1f580da3bb2919da8062c67b2d3c2b44a2212f8e2fd12211c4bd816b117617
Source0:        https://codeload.github.com/JodaOrg/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
Joda-Convert converts objects to and from strings through annotations
and a registry of built-in and custom converters.

%prep
%autosetup
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-site-plugin
# Surefire runs the modular tests directly using the system dependencies.
%pom_remove_plugin :maven-dependency-plugin
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration/pom:argLine"
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :jacoco-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
