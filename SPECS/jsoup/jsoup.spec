# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Jsoup is needed while the Maven plugin and web integration test tools are built.
%bcond parser_stage 1

Name:           jsoup
Version:        1.24.1
Release:        %autorelease
Summary:        Java HTML parser
License:        MIT
URL:            https://jsoup.org/
VCS:            git:https://github.com/jhy/jsoup.git
#!RemoteAsset:  sha256:a65e10cf0392bab6d90f2c8218b6eeebadcc472d09290a4a08e215de1535c1b5
Source0:        https://github.com/jhy/jsoup/archive/refs/tags/jsoup-%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

%if %{with parser_stage}
BuildOption(build):  -j
BuildOption(build):  -f
%else
BuildOption(build):  -j
%endif

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(org.jspecify:jspecify)
%if %{without parser_stage}
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
%endif

%description
Jsoup parses HTML and provides APIs for modifying, querying, and
sanitizing documents.

%prep
%autosetup -n jsoup-jsoup-%{version}

%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :japicmp-maven-plugin
%pom_remove_plugin :maven-failsafe-plugin
%if %{with parser_stage}
# The Netty BOM only manages test server dependencies.
# The build helper only registers Java 11 test sources.
%pom_remove_plugin :build-helper-maven-plugin
%pom_remove_dep io.netty:netty-bom
%pom_remove_plugin :maven-bundle-plugin
%pom_xpath_remove -f pom:manifestFile
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:scope='test']"
%endif

%files -f .mfiles
%doc README.md CHANGES.md
%license LICENSE

%changelog
%autochangelog
