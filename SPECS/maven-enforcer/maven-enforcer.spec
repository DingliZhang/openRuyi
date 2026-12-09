# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap the Maven plugin descriptor generator.
%bcond bootstrap 1

Name:           maven-enforcer
Version:        3.6.2
Release:        %autorelease
Summary:        Maven build environment and dependency rules
License:        Apache-2.0
URL:            https://maven.apache.org/enforcer/
VCS:            git:https://github.com/apache/maven-enforcer.git
#!RemoteAsset:  sha256:755cdd480418bfd03ac251ab901d2081a383b6d4e9b1ff6bbbf9caca8fb80d3e
Source0:        https://archive.apache.org/dist/maven/enforcer/enforcer-%{version}-source-release.zip
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%endif
BuildRequires:  unzip
BuildRequires:  mvn(org.apache-extras.beanshell:bsh)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:45)

%description
The Maven Enforcer plugin checks Maven and Java versions, dependencies,
and project configuration. The package includes the rule API, built-in
rules, and the Maven extension.

%prep
%autosetup -n enforcer-%{version}

# The downstream build skips the plugin's external integration builds.
%pom_remove_plugin -r :maven-invoker-plugin

# Enforcer cannot run its own checks while the plugin is being built.
%pom_add_plugin org.apache.maven.plugins:maven-enforcer-plugin . \
    '<executions>
       <execution><id>enforce-maven-version</id><phase>none</phase></execution>
       <execution><id>enforce-java-version</id><phase>none</phase></execution>
       <execution><id>enforce-bytecode-version</id><phase>none</phase></execution>
     </executions>'
%pom_add_plugin org.apache.maven.plugins:maven-checkstyle-plugin . \
    '<executions><execution><id>checkstyle-check</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.apache.rat:apache-rat-plugin . \
    '<executions><execution><id>rat-check</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.apache.maven.plugins:maven-remote-resources-plugin . \
    '<executions><execution><id>process-resource-bundles</id><phase>none</phase></execution></executions>'

%build
%mvn_build -j -f

%install
%mvn_install

%check
jar tf maven-enforcer-plugin/target/maven-enforcer-plugin-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
