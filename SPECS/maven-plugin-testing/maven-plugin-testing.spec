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
# Keep nested builds of the upstream test plugin offline.
# Downstream for https://github.com/apache/maven-plugin-testing/tree/maven-plugin-testing-3.3.0
Patch2001:      2001-build-the-plugin-test-fixture-offline.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.shared:maven-invoker) = 2.0.11
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-file)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:24)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-resolver-provider)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata) = 2.2.0
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.easymock:easymock) = 5.7.0
BuildRequires:  unzip

%description
Apache Maven Plugin Testing provides a Maven project and plugin container
for testing Maven Mojos, tools for constructing and running Maven builds in
test repositories, and shared test fixtures and mock utilities.

%prep
%autosetup -p1

%pom_remove_plugin :maven-enforcer-plugin
# The site plugin is only used for release documentation.
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-source-plugin maven-plugin-testing-harness
%pom_change_dep -r org.apache.maven:maven-aether-provider org.apache.maven:maven-resolver-provider:3.9.11:provided
%pom_xpath_set pom:project/pom:properties/pom:plexusVersion 2.2.0
%pom_change_dep org.easymock:easymock org.easymock:easymock:5.7.0 maven-test-tools

for module in maven-plugin-testing-harness maven-plugin-testing-tools maven-test-tools; do
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 NOTICE "$module/src/main/resources/META-INF/NOTICE"
done

%check
jar tf maven-plugin-testing-harness/target/maven-plugin-testing-harness-%{version}.jar |
    grep -Fx 'org/apache/maven/plugin/testing/AbstractMojoTestCase.class'
unzip -p maven-plugin-testing-tools/target/maven-plugin-testing-tools-%{version}.jar META-INF/plexus/components.xml |
    grep -F 'org.apache.maven.shared.test.plugin.RepositoryTool'
jar tf maven-test-tools/target/maven-test-tools-%{version}.jar |
    grep -Fx 'org/apache/maven/shared/tools/easymock/MockManager.class'

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
