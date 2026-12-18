# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           jline-2
Version:        2.14.6
Release:        %autorelease
Summary:        Console input library for applications using the JLine 2 API
License:        BSD-3-Clause
URL:            https://github.com/jline/jline2
VCS:            git:https://github.com/jline/jline2.git
#!RemoteAsset:  sha256:c6205afb214288cd8ef53f1ea1243ba9388c84b55c929f0b9e6cee7757c6efac
Source0:        https://codeload.github.com/jline/jline2/tar.gz/refs/tags/jline-%{version}#/jline2-jline-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Use the Jansi 2 API in JLine 2.
Patch2000:      2000-use-system-jansi-2.patch
# Exercise JLine terminal configuration in the build environment.
Patch2001:      2001-run-terminal-tests-with-real-environment.patch

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.fusesource.jansi:jansi)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:9)

%description
This library provides command history, line editing, tab completion
and terminal handling through the jline.console API.

%prep
%autosetup -n jline2-jline-%{version} -p1
# Do not embed or export Jansi. Use the system library for ANSI processing.
%pom_remove_plugin :maven-shade-plugin
%pom_xpath_set //pom:Export-Package 'jline.*;-noimport:=true'
%pom_xpath_set //pom:Import-Package 'com.cloudius.util;resolution:=optional,sun.misc;resolution:=optional,javax.swing;resolution:=optional,*'
jansi_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.fusesource.jansi:jansi)')"
%pom_xpath_set pom:jansi.version "$jansi_version"

# Fork the two terminal tests with their own environment in Surefire.
%pom_remove_dep org.powermock:
%pom_remove_dep org.easymock:
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_xpath_remove 'pom:arg[text()="-Werror"]'

%files -f .mfiles
%doc README.md CHANGELOG.md
%license LICENSE.txt

%changelog
%autochangelog
