# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hibernate-validator-6
Version:        6.2.6.Final
Release:        %autorelease
Summary:        Reference implementation of Bean Validation 2.0
License:        Apache-2.0
URL:            https://github.com/hibernate/hibernate-validator
VCS:            git:https://github.com/hibernate/hibernate-validator.git
#!RemoteAsset:  sha256:668e3446edd434a3b01927316c8140420bd834271d25345dad1485481cc8ee77
Source0:        https://codeload.github.com/hibernate/hibernate-validator/tar.gz/refs/tags/%{version}#/hibernate-validator-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -pl
BuildOption(build):  :hibernate-validator-parent,:hibernate-validator
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml:classmate)
BuildRequires:  mvn(com.thoughtworks.paranamer:paranamer)
BuildRequires:  mvn(jakarta.el:jakarta.el-api:3)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api)
BuildRequires:  mvn(javax.money:money-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.tomcat:tomcat-jasper-el:9)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(org.openjfx:javafx-base)

%description
Hibernate Validator checks Java object constraints both through
annotations and XML mappings. This release implements the javax.validation
namespace of the Bean Validation API.

%prep
%autosetup -n hibernate-validator-%{version}

# Arquillian only manages dependencies of the container test suite.
%pom_xpath_remove "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId='arquillian-bom']"
# Build the engine with the Java EE-compatible Expression Language API
# and the implementation from Tomcat.
%pom_change_dep org.glassfish:jakarta.el org.apache.tomcat:tomcat-jasper-el:9 engine
%pom_add_dep jakarta.el:jakarta.el-api:3:provided engine
%pom_add_plugin :maven-compiler-plugin engine '
    <configuration>
      <annotationProcessors>
        <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
      </annotationProcessors>
    </configuration>'
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :maven-checkstyle-plugin engine
%pom_remove_plugin :forbiddenapis engine
%pom_remove_plugin :japicmp-maven-plugin engine
%pom_remove_plugin :maven-surefire-report-plugin engine
# The upstream distribution profile attaches a separate Javadoc archive.
%pom_remove_plugin :maven-javadoc-plugin engine

%files -f .mfiles
%doc README.md
%license license.txt copyright.txt

%changelog
%autochangelog
