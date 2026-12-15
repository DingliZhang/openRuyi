# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# maven-local needs this plugin in every Maven build root.
%bcond bootstrap 1

Name:           maven-jar-plugin
Version:        3.3.0
Release:        %autorelease
Summary:        Maven plugin for creating JAR files
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-jar-plugin/
VCS:            git:https://github.com/apache/maven-jar-plugin.git
# Use the Aliyun mirror of Maven Central for OBS source downloads.
#!RemoteAsset:  sha256:87d77c76b594d5ebb6d719d5ea5ccd1249411183ff243e50d6c315c358307b4f
Source0:        https://maven.aliyun.com/repository/central/org/apache/maven/plugins/%{name}/%{version}/%{name}-%{version}-source-release.zip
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
%autosetup -p1

# Use the installed JAR plugin while assembling the plugin itself.
%pom_xpath_inject pom:pluginManagement/pom:plugins \
    '<plugin><artifactId>maven-jar-plugin</artifactId><version>SYSTEM</version></plugin>'

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
