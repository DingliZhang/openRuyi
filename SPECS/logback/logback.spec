# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           logback
Version:        1.2.13
Release:        %autorelease
Summary:        Java logging framework for SLF4J
License:        EPL-1.0 OR LGPL-2.1-only
URL:            https://logback.qos.ch/
#!RemoteAsset:  sha256:afc92b1002225522c8c2fbc49ffce2fa8f7e70f84500defcc7ff1f4ced0e3410
Source0:        https://codeload.github.com/qos-ch/logback/tar.gz/refs/tags/v_%{version}#/%{name}-v_%{version}.tar.gz
Patch2000:      2000-use-stackwalker-for-packaging-data.patch
Patch2001:      2001-use-subethasmtp-builder.patch
Patch2002:      2002-synchronize-async-worker-tests.patch
Patch2003:      2003-check-caller-range-against-the-event.patch
Patch2004:      2004-use-felix-system-packages.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=11

BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.github.davidmoten:subethasmtp)
BuildRequires:  mvn(com.icegreen:greenmail)
BuildRequires:  mvn(com.sun.mail:javax.mail)
BuildRequires:  mvn(dom4j:dom4j)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.ant:ant-junit)
BuildRequires:  mvn(org.apache.ant:ant-junit4)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.main)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit47)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.codehaus.janino:janino)
BuildRequires:  mvn(org.fusesource.jansi:jansi)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:jul-to-slf4j)
BuildRequires:  mvn(org.slf4j:log4j-over-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-api::tests:)

%description
Logback Classic implements the SLF4J API with configurable loggers, filters
and appenders.

%package core
Summary:        Core classes for Logback

%description core
Logback Core provides layouts, encoders, configuration and appender support.

%package tests
Summary:        Test fixtures for the Logback modules
Requires:       %{name} = %{version}-%{release}
Requires:       mvn(junit:junit)
Requires:       mvn(org.hamcrest:hamcrest)
Requires:       mvn(org.mockito:mockito-core)

%description tests
This package contains the upstream core and classic test classifiers.

%prep
%autosetup -n %{name}-v_%{version} -p1
# Build the SLF4J backend without the Tomcat access logger or web site.
%pom_disable_module logback-access
%pom_disable_module logback-site
%pom_disable_module logback-examples
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :findbugs-maven-plugin
%pom_change_dep javax.mail:mail com.sun.mail:javax.mail . logback-core logback-classic
%pom_change_dep log4j:log4j ch.qos.reload4j:reload4j logback-classic
%pom_change_dep org.subethamail:subethasmtp com.github.davidmoten:subethasmtp logback-classic
sed -i 's/org.mockito.Matchers/org.mockito.ArgumentMatchers/' logback-core/src/test/java/ch/qos/logback/core/net/AbstractSocketAppenderIntegrationTest.java
# The CAL10N demo is a standalone main program. The SLF4J integration
# module has no main classes and supplies no fixtures to these tests.
rm logback-classic/src/test/java/ch/qos/logback/classic/issue/DarioCampagna/Main.java
%pom_remove_dep org.slf4j:slf4j-ext logback-classic
%pom_remove_dep ch.qos.cal10n.plugins:maven-cal10n-plugin logback-classic
%pom_remove_dep org.slf4j:integration logback-classic

# Mockito copies the private state of the two JDK objects used as spies.
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration" '
    <argLine>--add-opens=java.base/java.io=ALL-UNNAMED --add-opens=java.base/java.util.concurrent=ALL-UNNAMED</argLine>' logback-core

# Use the SLF4J artifact Maven resolved in both Ant test suites.
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-antrun-plugin']/pom:dependencies" '
    <dependency>
      <groupId>org.apache.ant</groupId>
      <artifactId>ant-junit4</artifactId>
      <version>any</version>
    </dependency>' logback-classic
%pom_add_dep org.hamcrest:hamcrest:any:test logback-classic
sed -i '/<path id="basicClasspath">/a\        <pathelement location="${org.hamcrest:hamcrest:jar}"/>' logback-classic/integration.xml
mkdir -p logback-examples/lib
sed -i 's/slf4j-api-${slf4j.version}.jar/slf4j-api.jar/g' logback-classic/{osgi-build,integration}.xml
sed -i -e 's/JavaSE-1.6/JavaSE-11/' -e 's/<forkCount>1C/<forkCount>4/' logback-{core,classic}/pom.xml
for module in logback-core logback-classic; do
    %pom_xpath_inject 'pom:execution[pom:id="bundle-test-jar"]' '
      <configuration><archive combine.self="override"/></configuration>' "$module"
    %mvn_package ":$module:jar:tests:" tests
done
%mvn_package :logback-core core

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%files core -f .mfiles-core
%license LICENSE.txt

%files tests -f .mfiles-tests
%license LICENSE.txt

%changelog
%autochangelog
