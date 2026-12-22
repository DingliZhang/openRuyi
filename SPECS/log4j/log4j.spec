# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           log4j
Version:        2.26.1
Release:        %autorelease
Summary:        Apache Log4j logging framework for Java
License:        Apache-2.0
URL:            https://logging.apache.org/log4j/2.x/
VCS:            git:https://github.com/apache/logging-log4j2.git
#!RemoteAsset:  sha256:e6ed2443b84159f4e49d2ea5951e23e6d3057de2f923b69371b7b5c08875d541
Source0:        https://codeload.github.com/apache/logging-log4j2/tar.gz/refs/tags/rel/%{version}#/logging-log4j2-rel-%{version}.tar.gz
# Use the system Disruptor 4 handlers for async loggers and logger configs.
Patch0:         2000-use-disruptor-4-handlers.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(com.conversantmedia:disruptor)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-xml)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.lmax:disruptor) >= 4
BuildRequires:  mvn(com.sun.mail:javax.mail)
BuildRequires:  mvn(jakarta.jms:jakarta.jms-api)
BuildRequires:  mvn(javax.activation:javax.activation-api)
BuildRequires:  mvn(javax.mail:javax.mail-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-csv)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.kafka:kafka-clients)
BuildRequires:  mvn(org.apache.logging:logging-parent:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-clean-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.jctools:jctools-core)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.13.4)
BuildRequires:  mvn(org.mockito:mockito-bom:pom:)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.zeromq:jeromq)

%description
Apache Log4j supplies the logging API and configurable logging components
for Java applications.

%package 1.2-api
Summary:        Compatibility layer for applications using the Log4j 1.2 API

%description 1.2-api
This adapter routes calls to the legacy Log4j 1.2 API through Log4j 2.

%package slf4j-impl
Summary:        Log4j binding for SLF4J 1.7

%description slf4j-impl
This binding routes logging events from SLF4J 1.7 to Log4j 2.

%package slf4j2-impl
Summary:        Log4j binding for SLF4J 2

%description slf4j2-impl
This binding routes logging events from SLF4J 2 to Log4j 2.

%package jul
Summary:        Log4j bridge for java.util.logging

%description jul
This bridge routes messages from the Java Util Logging API to Log4j.

%package web
Summary:        Log4j integration for Java servlet applications

%description web
This module manages Log4j initialization and shutdown in servlet containers.

%prep
%autosetup -n logging-log4j2-rel-%{version} -p1
%pom_xpath_remove "pom:modules/pom:module[not(.='log4j-parent' or .='log4j-api-java9' or .='log4j-api' or .='log4j-core-java9' or .='log4j-core' or .='log4j-layout-template-json' or .='log4j-1.2-api' or .='log4j-slf4j-impl' or .='log4j-slf4j2-impl' or .='log4j-web' or .='log4j-jul')]"

# Omit site generation, Gradle metadata and release-time source analysis.
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :log4j-docgen-maven-plugin
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-resources-plugin']/pom:dependencies"
%pom_remove_plugin :maven-enforcer-plugin log4j-parent
%pom_remove_plugin :gmavenplus-plugin log4j-parent
%pom_remove_plugin :gradle-module-metadata-maven-plugin log4j-parent
%pom_remove_dep :groovy-bom log4j-parent
%pom_remove_dep :jakarta.jakartaee-bom log4j-parent
%pom_remove_dep :spring-framework-bom log4j-parent

# The distribution builds these annotations in their upstream aggregate jars.
%pom_change_dep :biz.aQute.bnd.annotation biz.aQute.bnd:biz.aQute.bndlib log4j-parent
%pom_change_dep :org.osgi.annotation.bundle org.osgi:osgi.annotation log4j-parent
%pom_remove_dep :org.osgi.annotation.versioning log4j-parent

# Bnd derives "jspecify" from the file name when the descriptor is
# under META-INF/versions/9. Use the module name from that descriptor.
sed -i 's/org.jspecify;transitive=false/org.jspecify;substitute="jspecify";transitive=false/' \
    log4j-{api,core}/pom.xml

# The Jakarta Messaging 2.0 release still provides the javax.jms packages.
%pom_change_dep javax.jms:javax.jms-api jakarta.jms:jakarta.jms-api log4j-parent log4j-core log4j-1.2-api

# Keep the Log4j and GraalVM processors, omit the documentation generator.
%pom_xpath_remove "pom:execution[pom:id='define-log4jDocgenDescriptorFilepath']" log4j-parent
%pom_xpath_remove "pom:annotationProcessorPaths/pom:path[pom:artifactId='log4j-docgen']" log4j-parent
%pom_xpath_remove "pom:annotationProcessors/pom:processor[contains(., '.docgen.')]" log4j-parent
%pom_xpath_remove "pom:compilerArgs/pom:arg[starts-with(., '-Alog4j.docgen.')]" log4j-parent

%pom_xpath_set pom:properties/pom:slf4j2.version 2 log4j-slf4j2-impl

# Both Java 9 class sets ship in the corresponding multi-release JARs.
%mvn_package :log4j-api-java9 __noinstall
%mvn_package :log4j-core-java9 __noinstall
%mvn_package :log4j-1.2-api 1.2-api
%mvn_package :log4j-slf4j-impl slf4j-impl
%mvn_package :log4j-slf4j2-impl slf4j2-impl
%mvn_package :log4j-jul jul
%mvn_package :log4j-web web

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt NOTICE.txt

%files 1.2-api -f .mfiles-1.2-api
%license LICENSE.txt NOTICE.txt

%files slf4j-impl -f .mfiles-slf4j-impl
%license LICENSE.txt NOTICE.txt

%files slf4j2-impl -f .mfiles-slf4j2-impl
%license LICENSE.txt NOTICE.txt

%files jul -f .mfiles-jul
%license LICENSE.txt NOTICE.txt

%files web -f .mfiles-web
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
