# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           parsson
Version:        1.1.9
Release:        %autorelease
Summary:        Eclipse implementation of Jakarta JSON Processing
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://eclipse-ee4j.github.io/parsson/
VCS:            git:https://github.com/eclipse-ee4j/parsson.git
#!RemoteAsset:  sha256:8f70ad571ce37a0d1dcddd66c318536da74e96375c2dbee668917f29ea1e8c64
Source0:        https://codeload.github.com/eclipse-ee4j/parsson/tar.gz/refs/tags/%{version}#/parsson-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -DskipSBOM
BuildOption(build):  -pl
BuildOption(build):  :parsson
BuildOption(build):  -am
BuildOption(build):  -DbuildNumber=6087705a6784bf49e668bf98bc06acd25c5accfc

BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.json:jakarta.json-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.hamcrest:hamcrest-core)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)

%description
Eclipse Parsson implements the Jakarta JSON Processing API. It supplies
the service provider for the object model and streaming interfaces.

%prep
%autosetup
# Use the release commit to populate the build identifier.
%pom_remove_plugin :buildnumber-maven-plugin
%pom_remove_plugin :maven-source-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
