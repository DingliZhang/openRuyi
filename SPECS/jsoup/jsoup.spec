# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Jsoup is needed while the Maven plugin and web integration test tools are built.
%bcond parser_stage 1

Name:           jsoup
Version:        1.16.1
Release:        %autorelease
Summary:        Java HTML parser
License:        MIT
URL:            https://jsoup.org/
VCS:            git:https://github.com/jhy/jsoup.git
#!RemoteAsset:  sha256:7303b4cbb757f0857ca9226c9b357d65f92b386d4a38f14fe63f44e034e4b122
Source0:        https://github.com/jhy/jsoup/archive/refs/tags/jsoup-%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        ParseHtml.java
BuildArch:      noarch
BuildSystem:    maven

%if %{with parser_stage}
BuildOption(build):  -j -f
%else
BuildOption(build):  -j
%endif

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
%if %{without parser_stage}
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
%endif

%description
Jsoup parses HTML and provides APIs for modifying, querying, and
sanitizing documents.

%prep
%autosetup -n jsoup-jsoup-%{version}

%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :japicmp-maven-plugin
%pom_remove_plugin :maven-failsafe-plugin
%if %{with parser_stage}
%pom_remove_plugin :maven-bundle-plugin
%pom_xpath_remove -f pom:manifestFile
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:scope='test']"
%endif

%check
java --class-path target/%{name}-%{version}.jar %{SOURCE1}

%files -f .mfiles
%doc README.md CHANGES
%license LICENSE

%changelog
%autochangelog
