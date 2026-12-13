# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           shrinkwrap
Version:        2.0.1.Final
Release:        %autorelease
Summary:        Java API for constructing and manipulating archives
License:        Apache-2.0
URL:            https://github.com/shrinkwrap/shrinkwrap
VCS:            git:https://github.com/shrinkwrap/shrinkwrap.git
#!RemoteAsset:  sha256:11feae5dfc60d33b242cbeccd2df3b86ce7597b115d070535d71ef5d3dc5cf16
Source0:        https://codeload.github.com/shrinkwrap/shrinkwrap/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)

%description
ShrinkWrap creates Java archives in memory and supports importing,
exporting and modifying their contents. It includes the service provider
interface, the standard implementation and the Maven BOM.

%prep
%autosetup
# The distribution archive and Checkstyle resources are for upstream releases.
%pom_disable_module dist
%pom_disable_module build-resources
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :jacoco-maven-plugin
# This reactor has regular JPMS descriptors. The parent's multi-release
# class path would put the module descriptor outside Surefire's module path.
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-surefire-plugin"]' '
  <executions><execution>
    <id>default-test</id>
    <configuration>
      <classesDirectory>${project.build.outputDirectory}</classesDirectory>
      <additionalClasspathElements combine.self="override"/>
    </configuration>
  </execution></executions>'
%mvn_package :shrinkwrap-jpms-tests __noinstall

# Build the class-loader fixture from the upstream nested class.
fixtures=impl-base/src/test/resources
tests=impl-base/src/test/java/org/jboss/shrinkwrap/impl/base
rm "$fixtures/cl-test.jar" "$fixtures/hsqldb.jar"
mkdir -p fixture/classes
sed -e 's/^package .*/package test.classloader;/' \
    -e 's/DummyClassParent/DummyClass/g' -e 's/ParentInnerClass/DummyInnerClass/g' \
    "$tests/spec/donotchange/DummyClassParent.java" > fixture/DummyClass.java
javac --release 8 -d fixture/classes fixture/DummyClass.java
jar cf "$fixtures/cl-test.jar" -C fixture/classes .
# The ZIP round trip needs an opaque nested archive, not a database driver.
jar cf "$fixtures/nested.jar" -C fixture/classes . LICENSE NOTICE.txt
sed -i 's/hsqldb\.jar/nested.jar/g' "$tests/exporter/ZipExporterTestCase.java"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE.txt

%changelog
%autochangelog
