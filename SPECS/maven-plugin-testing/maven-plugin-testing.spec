# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-plugin-testing
Version:        3.3.0
Release:        %autorelease
Summary:        Tools for testing Maven plugins
License:        Apache-2.0
URL:            https://maven.apache.org/plugin-testing/
VCS:            git:https://github.com/apache/maven-plugin-testing.git
#!RemoteAsset:  sha256:e59a7fc8179f0cd659875d94c396020a66f1c8c2b716c00ef9d39623b2926f97
Source0:        https://archive.apache.org/dist/maven/plugin-testing/%{name}-%{version}-source-release.zip
# Match the repository and collector interfaces in the packaged Maven 3.9.
Patch0:         2000-adapt-harness-to-maven-3.9.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.source=8 -Dmaven.compiler.target=8

BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.shared:maven-invoker)
# ProjectToolTest builds its Maven plugin fixture through the package phase.
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-file)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:24)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-resolver-provider)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.easymock:easymock)
BuildRequires:  unzip

%description
Apache Maven Plugin Testing provides a Maven project and plugin container
for testing Maven Mojos, along with tools for Maven integration tests.

%prep
%autosetup -p1

%pom_remove_plugin :maven-enforcer-plugin
# Site publication is separate from building the test harness.
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-source-plugin maven-plugin-testing-harness
%pom_change_dep -r org.apache.maven:maven-aether-provider org.apache.maven:maven-resolver-provider:3.9.11:provided

install -Dpm 0644 LICENSE maven-plugin-testing-harness/src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE maven-plugin-testing-harness/src/main/resources/META-INF/NOTICE

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
