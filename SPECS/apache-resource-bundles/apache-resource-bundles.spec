# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-resource-bundles
Version:        1.8
Release:        %autorelease
Summary:        License and release templates for Apache Maven projects
License:        Apache-2.0
URL:            https://maven.apache.org/apache-resource-bundles/
VCS:            git:https://github.com/apache/maven-apache-resources.git
#!RemoteAsset:  sha256:1d34de37521aa505d18b379091785d0e7f9c8537274c0f85b814eacb732ac18a
Source0:        https://archive.apache.org/dist/maven/resources/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Prun-its

BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-clean-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-install-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-verifier)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.apache.maven:maven-settings-builder)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  unzip

%description
Apache Maven projects use these reusable resource bundles to generate
licenses, notices, and release archives.

%prep
%autosetup

# Maven Verifier 2 expects the caller to supply the Maven settings builder.
%pom_add_dep org.apache.maven:maven-settings-builder:any:test source-release

# Preserve the older group ID used by ASF parent POMs and Maven projects.
%mvn_alias :apache-jar-resource-bundle org.apache:

# Make the freshly built descriptor and parent available to the nested
# Maven Verifier builds in the upstream integration-test repository.
%pom_remove_plugin :maven-invoker-plugin source-release
%pom_add_plugin :maven-install-plugin source-release '
  <executions>
    <execution>
      <id>install-parent</id>
      <phase>pre-integration-test</phase>
      <goals><goal>install-file</goal></goals>
      <configuration>
        <file>${project.basedir}/../pom.xml</file>
        <pomFile>${project.basedir}/../pom.xml</pomFile>
        <localRepositoryPath>${project.build.directory}/it-repo</localRepositoryPath>
      </configuration>
    </execution>
    <execution>
      <id>install-jar-bundle</id>
      <phase>pre-integration-test</phase>
      <goals><goal>install-file</goal></goals>
      <configuration>
        <file>${project.basedir}/../jar/target/apache-jar-resource-bundle-${project.version}.jar</file>
        <pomFile>${project.basedir}/../jar/pom.xml</pomFile>
        <localRepositoryPath>${project.build.directory}/it-repo</localRepositoryPath>
      </configuration>
    </execution>
    <execution>
      <id>install-descriptor</id>
      <phase>pre-integration-test</phase>
      <goals><goal>install-file</goal></goals>
      <configuration>
        <file>${project.build.directory}/${project.build.finalName}.jar</file>
        <pomFile>${project.basedir}/pom.xml</pomFile>
        <localRepositoryPath>${project.build.directory}/it-repo</localRepositoryPath>
      </configuration>
    </execution>
  </executions>'
# The shared-resources IT must exercise this build instead of downloading 1.4.
%pom_xpath_set pom:resourceBundle "org.apache.apache.resources:apache-jar-resource-bundle:%{version}" \
    source-release/src/test/resources/maven-projects/shared-resources
sed -i '/Verifier verifier = new Verifier/a\        verifier.addCliArgument("--offline");' \
    source-release/src/test/java/org/apache/its/util/TestUtils.java
%mvn_package org.apache.resources.sample: __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
