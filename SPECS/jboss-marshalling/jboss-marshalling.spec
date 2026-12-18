# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jboss-marshalling
Version:        2.3.0
Release:        %autorelease
Summary:        JBoss object marshalling API and protocol implementations
License:        Apache-2.0
URL:            https://github.com/jboss-remoting/jboss-marshalling
VCS:            git:https://github.com/jboss-remoting/jboss-marshalling.git
#!RemoteAsset:  sha256:624633bb3d6bfd9275cd801ea4f5f19eb1757479e5002e85825a1aa81b499952
Source0:        https://codeload.github.com/jboss-remoting/jboss-marshalling/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit3)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-testng)
BuildRequires:  mvn(org.jboss.modules:jboss-modules)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)
BuildRequires:  mvn(org.testng:testng)

%description
JBoss Marshalling provides a Java object serialization API, the River
protocol and a Java serialization compatible implementation.

%prep
%autosetup
%pom_remove_plugin -r :jacoco-maven-plugin
# The system JAR plugin predates automatic multi-release detection.
# Enable the Java 16 record implementation shipped in the API JAR.
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:configuration/pom:archive/pom:manifestEntries" \
    '<Multi-Release>true</Multi-Release>' api
# API tests run before packaging. Put the record implementation ahead
# of the Java 11 fallback just as the JVM does for the finished JAR.
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-surefire-plugin"]' '
  <executions><execution>
    <id>default-test</id>
    <configuration>
      <classesDirectory>${project.build.outputDirectory}/META-INF/versions/16</classesDirectory>
      <additionalClasspathElements combine.self="override">
        <additionalClasspathElement>${project.build.outputDirectory}</additionalClasspathElement>
      </additionalClasspathElements>
    </configuration>
  </execution></executions>' api
%mvn_package :tests __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
