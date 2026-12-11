# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-war-plugin
Version:        3.4.0
Release:        %autorelease
Summary:        Maven plugin for packaging web application archives
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-war-plugin/
VCS:            git:https://github.com/apache/maven-war-plugin.git
#!RemoteAsset:  sha256:85f9e64c50b82ec57d3c15f902839734e84dccc98264b2e4c4c41babad8a7e9b
Source0:        https://archive.apache.org/dist/maven/plugins/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:39)
BuildRequires:  mvn(org.apache.maven.shared:maven-filtering)
BuildRequires:  mvn(org.apache.maven.shared:maven-mapping)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  unzip

%description
The Maven WAR Plugin packages Java web applications into WAR archives
and provides archive overlay and exploded-directory goals.

%prep
%autosetup

install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%check
unzip -p target/%{name}-%{version}.jar META-INF/maven/plugin.xml > target/plugin.xml
grep -F '<goal>war</goal>' target/plugin.xml
grep -F '<goal>exploded</goal>' target/plugin.xml
test -n "$(find target/surefire-reports -name 'TEST-*.xml' -print -quit)"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
