# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap the Maven plugin descriptor generator and parent POM.
%bcond bootstrap 1

Name:           maven-antrun-plugin
Version:        3.1.0
Release:        %autorelease
Summary:        Maven plugin for running Apache Ant tasks
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-antrun-plugin/
VCS:            git:https://github.com/apache/maven-antrun-plugin.git
#!RemoteAsset:  sha256:76773effbb33efdc28d91219e473b2142dac2da40686dd123d7d4d785dc81942
Source0:        https://archive.apache.org/dist/maven/plugins/%{name}-%{version}-source-release.zip
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
%endif
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.ant:ant)

%description
The Apache Maven AntRun Plugin runs Ant targets inside a Maven build.

%prep
%autosetup

%build
%mvn_build -j -f

%install
%mvn_install

%check
jar tf target/%{name}-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
