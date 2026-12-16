# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           gmetric4j
Version:        1.0.10
Release:        %autorelease
Summary:        Ganglia metric publisher for Java
License:        MIT
URL:            https://github.com/ganglia/gmetric4j
VCS:            git:https://github.com/ganglia/gmetric4j.git
#!RemoteAsset:  sha256:ce9b4b653c19e9c55e00aa038f7441102c20c8d43333a877e58f90319e5b2697
Source0:        https://codeload.github.com/ganglia/gmetric4j/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(org.acplt.remotetea:remotetea-oncrpc)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)

%description
Gmetric4j sends application metrics to a Ganglia monitoring daemon
over the network. It implements the Ganglia XDR wire format.

%prep
%autosetup
# A second jar-plugin entry only attaches the upstream test JAR.
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-jar-plugin' and pom:executions]"
%pom_xpath_set "//pom:configuration/pom:source" 8
%pom_xpath_set "//pom:configuration/pom:target" 8
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-assembly-plugin

%files -f .mfiles
%doc README
%license COPYING

%changelog
%autochangelog
