# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           univocity-parsers
Version:        2.9.1
Release:        %autorelease
Summary:        Readers and writers for delimited text formats
License:        Apache-2.0
URL:            https://github.com/uniVocity/univocity-parsers
#!RemoteAsset:  sha256:d9f377d6fb2e98afd2e83a544ee0762885816908cb3b909679bcc9ef4175dd35
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# The upstream tests require TestNG, HSQLDB, and the separate output tester.
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  maven-local

%description
Univocity Parsers provides Java parsing and writing APIs for CSV, TSV,
and fixed-width text formats.

%prep
%autosetup
%pom_remove_plugin org.sonatype.plugins:nexus-staging-maven-plugin
%pom_remove_plugin org.apache.felix:maven-bundle-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_xpath_remove 'pom:archive/pom:manifestFile'
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:scope='test']"
%pom_xpath_inject 'pom:archive' '<manifestEntries><Automatic-Module-Name>com.univocity.parsers</Automatic-Module-Name></manifestEntries>'

%files -f .mfiles
%doc README.md
%license LICENSE-2.0.html

%changelog
%autochangelog
