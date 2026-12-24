# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hdrhistogram
Version:        2.2.2
Release:        %autorelease
Summary:        High dynamic range histograms for Java
License:        CC0-1.0 OR BSD-2-Clause
URL:            https://github.com/HdrHistogram/HdrHistogram
VCS:            git:https://github.com/HdrHistogram/HdrHistogram.git
#!RemoteAsset:  sha256:fb2fda72f3127f810d5c9d3f50f7d34978e8d0ef6d9f42c230d9297f5045543c
Source0:        https://codeload.github.com/HdrHistogram/HdrHistogram/tar.gz/refs/tags/HdrHistogram-%{version}#/HdrHistogram-HdrHistogram-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)

%description
HdrHistogram records counts over a configurable range of values with
bounded precision and supports percentile queries and histogram logs.

%prep
%autosetup -n HdrHistogram-HdrHistogram-%{version}
find . -name '*.jar' -delete
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
# XMvn installs the bundle directly from target. The upstream copy goal
# only duplicates it at the project root for the examples.
%pom_remove_plugin :maven-dependency-plugin
%pom_xpath_set "pom:plugin[pom:artifactId='maven-replacer-plugin']/pom:artifactId" replacer

%files -f .mfiles
%doc README.md
%license COPYING.txt LICENSE.txt

%changelog
%autochangelog
