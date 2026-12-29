# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# maven-local needs this plugin in every Maven build root.
%bcond bootstrap 1

Name:           maven-jar-plugin
Version:        3.5.1
Release:        %autorelease
Summary:        Maven plugin for creating JAR files
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-jar-plugin/
VCS:            git:https://github.com/apache/maven-jar-plugin.git
#!RemoteAsset:  sha256:d67f6156b2b86fb97818680def3172f58b1620add55474d26738220615e5c097
Source0:        https://archive.apache.org/dist/maven/plugins/%{name}-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  unzip
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:)
BuildRequires:  mvn(org.apache.maven.shared:file-management)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
%endif

%description
The Maven JAR Plugin packages compiled classes and resources into main and
test JAR archives.

%prep
%autosetup

# Use the installed JAR plugin while assembling the plugin itself.
%pom_xpath_inject pom:pluginManagement/pom:plugins \
    '<plugin><artifactId>maven-jar-plugin</artifactId><version>SYSTEM</version></plugin>'

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
