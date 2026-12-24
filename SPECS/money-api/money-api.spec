# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           money-api
Version:        1.1
Release:        %autorelease
Summary:        Java Money and Currency API
License:        Apache-2.0
URL:            https://github.com/JavaMoney/jsr354-api
VCS:            git:https://github.com/JavaMoney/jsr354-api.git
#!RemoteAsset:  sha256:d9d39e09300fd46364acdc8a00132cba41d89bf7e27b0fd08698a0c7602cee53
Source0:        https://codeload.github.com/JavaMoney/jsr354-api/tar.gz/refs/tags/%{version}#/jsr354-api-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)

%description
The JSR 354 API defines monetary amounts, currencies, rounding, conversion
and formatting services for Java applications.

%prep
%autosetup -n jsr354-api-%{version}
%pom_xpath_remove pom:build/pom:extensions
# Let the system Bnd plugin use its own logging dependencies.
%pom_xpath_remove "pom:plugin[pom:artifactId='bnd-maven-plugin']/pom:dependencies"
%pom_remove_plugin :maven-install-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :versions-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :asciidoctor-maven-plugin
%pom_remove_plugin :license-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
