# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-war-plugin
Version:        3.4.0
Release:        %autorelease
Summary:        Maven WAR Plugin
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-war-plugin/
VCS:            git:https://github.com/apache/maven-war-plugin.git
#!RemoteAsset:  sha256:85f9e64c50b82ec57d3c15f902839734e84dccc98264b2e4c4c41babad8a7e9b
Source0:        https://maven.aliyun.com/repository/central/org/apache/maven/plugins/%{name}/%{version}/%{name}-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.shared:maven-filtering)
BuildRequires:  mvn(org.apache.maven.shared:maven-mapping)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)

%description
The Maven WAR plugin builds web application archives from project output and
dependencies.

%prep
%autosetup -n %{name}-%{version}
%pom_remove_parent
sed -i '0,/  <artifactId>maven-war-plugin<\/artifactId>/s//  <groupId>org.apache.maven.plugins<\/groupId>\n  <artifactId>maven-war-plugin<\/artifactId>/' pom.xml
%pom_xpath_set pom:properties/pom:mavenVersion 3.9.11
%pom_xpath_set pom:properties/pom:mavenArchiverVersion 3.6.2
%pom_xpath_set pom:properties/pom:mavenFilteringVersion 3.3.2
%pom_change_dep :maven-plugin-annotations org.apache.maven.plugin-tools:maven-plugin-annotations:3.9.0
%pom_change_dep :commons-io commons-io:commons-io:2.20.0
%pom_change_dep :plexus-archiver org.codehaus.plexus:plexus-archiver:4.10.0
%pom_change_dep :plexus-interpolation org.codehaus.plexus:plexus-interpolation:1.27
%pom_change_dep :org.eclipse.sisu.plexus org.eclipse.sisu:org.eclipse.sisu.plexus:1.0.0
for dep in org.apache.maven:maven-compat junit:junit org.apache.maven.plugin-testing:maven-plugin-testing-harness; do
    %pom_remove_dep "$dep" || true
done
for plugin in org.apache.rat:apache-rat-plugin org.apache.maven.plugins:maven-invoker-plugin org.apache.maven.plugins:maven-enforcer-plugin; do
    %pom_remove_plugin "$plugin" || true
done
rm -rf src/test src/it

%build
%mvn_build -j -f -- -Dmaven.compiler.release=8

%install
%mvn_install

%check
jar tf target/%{name}-%{version}.jar | grep -Fx 'org/apache/maven/plugins/war/WarMojo.class'

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
