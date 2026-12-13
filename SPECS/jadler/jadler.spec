# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jadler
Version:        1.3.1
Release:        %autorelease
Summary:        HTTP service stubs for Java tests
License:        MIT
URL:            https://github.com/jadler-mocking/jadler
#!RemoteAsset:  sha256:75ced54756c64b2987709122c2ec6b1066e6d3b363cd81ed842098ff46fa84cb
Source0:        https://codeload.github.com/jadler-mocking/jadler/tar.gz/refs/tags/%{name}-pom-%{version}#/%{name}-%{name}-pom-%{version}.tar.gz
Patch2000:      2000-use-jetty-server-connector.patch
Patch2001:      2001-use-jdk-sockets-and-mockito-in-tests.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=11 -DargLine=-javaagent:%{_javadir}/byte-buddy/byte-buddy-agent.jar

BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.logback:logback-classic)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires:  mvn(org.apache.httpcomponents:fluent-hc)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.eclipse.jetty:jetty-http)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.mockito:mockito-inline)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Jadler starts an HTTP server for tests, returns responses configured
by the application and verifies the requests it receives. This package
includes the JDK and Jetty servers and the JUnit rule.

%prep
%autosetup -n %{name}-%{name}-pom-%{version} -p1
%pom_change_dep org.eclipse.jetty.orbit:javax.servlet javax.servlet:javax.servlet-api . jadler-jetty
%pom_add_dep org.eclipse.jetty:jetty-http:any jadler-jetty
%pom_remove_dep org.springframework: . jadler-junit jadler-all jadler-jetty
%pom_add_dep org.mockito:mockito-core:any:test jadler-jetty

# Enforce the JDK API level with javac --release instead of the Java 6 signature.
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
# Mutation coverage is a separate report from the unit and integration tests.
%pom_remove_plugin :pitest-maven -r

%files -f .mfiles
%doc README.md RELEASENOTES.md
%license LICENSE

%changelog
%autochangelog
