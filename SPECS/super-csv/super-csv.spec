# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           super-csv
Version:        2.4.0
Release:        %autorelease
Summary:        Java library for reading and writing CSV data
License:        Apache-2.0
URL:            https://github.com/super-csv/super-csv
VCS:            git:https://github.com/super-csv/super-csv.git
#!RemoteAsset:  sha256:aad082460a66088319d3169bd2ef4a325214761f9d3721cdf994460194ff5a54
Source0:        https://codeload.github.com/super-csv/super-csv/tar.gz/refs/tags/v%{version}#/super-csv-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Super CSV provides readers, writers, encoders and processors for
delimited data. Beeline uses it to export query results.

%prep
%autosetup
# Build the core API without optional adapters and benchmark projects.
%pom_xpath_remove "pom:modules/pom:module[.!='super-csv']"
%pom_remove_plugin :maven-assembly-plugin super-csv
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
