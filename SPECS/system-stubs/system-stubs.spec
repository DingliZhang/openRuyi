# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           system-stubs
Version:        2.1.8
Release:        %autorelease
Summary:        Java test utilities for isolating system resources
License:        MIT
URL:            https://github.com/webcompere/system-stubs
VCS:            git:https://github.com/webcompere/system-stubs.git
#!RemoteAsset:  sha256:c315c00ca466cd2b74e533dc6728661ea96e3e04b0ed7a2bfc761db9b8d5f176
Source0:        https://codeload.github.com/webcompere/system-stubs/tar.gz/refs/tags/system-stubs-parent-%{version}#/system-stubs-system-stubs-parent-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# The SystemExit tests exercise the SecurityManager API removed in Java 24.
BuildOption(build):  -j -- -Djvm=%{_jvmdir}/java-21-openjdk/bin/java -DargLine=-Djava.security.manager=allow

BuildRequires:  java-21-openjdk-headless
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-testng)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.testng:testng)

%description
System Stubs isolates system properties, environment variables, streams
and other process resources during Java tests. It includes support for
JUnit 4, JUnit Jupiter and TestNG.

%prep
%autosetup -n system-stubs-system-stubs-parent-%{version}
rm -f .mvn/wrapper/maven-wrapper.jar
%pom_remove_plugin -r :jacoco-maven-plugin
%pom_remove_plugin -r :maven-checkstyle-plugin
%pom_remove_plugin -r :spotbugs-maven-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-gpg-plugin

# Resolve the managed test libraries from the distribution.
%pom_remove_dep org.junit:junit-bom
%pom_remove_dep org.mockito:mockito-bom
%pom_change_dep org.junit.jupiter:junit-jupiter org.junit.jupiter:junit-jupiter:any system-stubs-core system-stubs-jupiter
%pom_change_dep org.mockito:mockito-junit-jupiter org.mockito:mockito-junit-jupiter:any system-stubs-core
%pom_change_dep org.mockito:mockito-core org.mockito:mockito-core:any system-stubs-junit4

# The Spring example embeds Jetty, whose tests need this library via
# H2 and PostgreSQL JDBC. Keep it separate from the Jupiter unit suite.
%pom_remove_dep :wiremock system-stubs-jupiter
%pom_remove_dep org.springframework.boot: system-stubs-jupiter
%pom_remove_dep :rest-assured system-stubs-jupiter
%pom_remove_dep org.eclipse.jetty: system-stubs-jupiter
# The Pioneer compatibility test is only enabled through JDK 16.
%pom_remove_dep :junit-pioneer system-stubs-jupiter
jupiter=system-stubs-jupiter/src/test/java/uk/org/webcompere/systemstubs/jupiter
mkdir integration-tests
mv "$jupiter"/examples/SpringAppWithDynamicPropertiesTest.java integration-tests/
mv "$jupiter"/compatibility/DoesNotPreventJUnitPioneerFromWorkingTest.java integration-tests/

%files -f .mfiles
%doc README.md History.md
%license LICENSE

%changelog
%autochangelog
