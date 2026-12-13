# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           reload4j
Version:        1.2.26
Release:        %autorelease
Summary:        Logging library compatible with the Log4j 1.2 API
License:        Apache-2.0
URL:            https://reload4j.qos.ch/
VCS:            git:https://github.com/qos-ch/reload4j.git
#!RemoteAsset:  sha256:5792ba331e481b6eebeab18e6c456a52f3125a6d939326d85ddb9c55b7fb508e
Source0:        https://codeload.github.com/qos-ch/reload4j/tar.gz/refs/tags/v_%{version}#/%{name}-v_%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.h2database:h2)
BuildRequires:  mvn(com.sun.mail:javax.mail)
BuildRequires:  mvn(jakarta.jms:jakarta.jms-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
Reload4j implements the Log4j 1.2 logging API. It includes appenders for
files, sockets, JDBC, JMS and SMTP.

%package tests
Summary:        Reload4j test classes
Requires:       %{name} = %{version}-%{release}
Requires:       mvn(com.h2database:h2)
Requires:       mvn(com.sun.mail:javax.mail)
Requires:       mvn(junit:junit)

%description tests
Test fixtures and test classes from the upstream reload4j test JAR.

%prep
%autosetup -n %{name}-v_%{version}
%pom_xpath_set pom:properties/pom:jdk.version 8
%pom_remove_plugin :maven-toolchains-plugin
# Without a toolchain, let Surefire use the JVM running Maven.
%pom_xpath_remove 'pom:profile[pom:id="toolchains"]'
%pom_remove_plugin :maven-source-plugin
# Surefire 3 dropped forkMode=pertest. The suites replace system
# properties and manipulate thread-local diagnostic contexts.
%pom_xpath_replace pom:forkMode '<reuseForks>false</reuseForks>'
# Bind the upstream test server to the same loopback address as its client.
sed -i 's/new ServerSocket(SocketServerTestCase.PORT)/new ServerSocket(SocketServerTestCase.PORT, 8, java.net.InetAddress.getByName("localhost"))/' \
    src/test/java/org/apache/log4j/net/ShortSocketServer.java

# Jakarta Messaging 2.0 and JavaMail 1.6 still export the javax APIs.
%pom_change_dep javax.jms:javax.jms-api jakarta.jms:jakarta.jms-api:any
%pom_change_dep javax.mail:mail com.sun.mail:javax.mail:any
# The tests classifier must not advertise the production OSGi bundle.
%pom_xpath_inject 'pom:execution[pom:id="bundle-test-jar"]' '
  <configuration><archive combine.self="override"/></configuration>' .
%mvn_package :reload4j:jar:tests: tests

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%files tests -f .mfiles-tests
%license LICENSE NOTICE

%changelog
%autochangelog
