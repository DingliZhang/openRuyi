# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           janino
Version:        3.1.12
Release:        %autorelease
Summary:        Embeddable Java compiler and common compiler API
License:        BSD-3-Clause
URL:            https://janino-compiler.github.io/janino/
VCS:            git:https://github.com/janino-compiler/janino.git
#!RemoteAsset:  sha256:41379b2d5f310e6808ef047101a742a1ad31503bbd78a2fbe9b8ca7cf851f46c
Source0:        https://codeload.github.com/janino-compiler/janino/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# The compiler suite exercises Java 7 source levels and the SecurityManager sandbox.
BuildOption(build):  -j -- -f janino-parent/pom.xml -Dmaven.compiler.source=8 -Dmaven.compiler.target=8 -Djvm=%{_jvmdir}/java-17-openjdk/bin/java

BuildRequires:  maven-local
BuildRequires:  java-17-openjdk-devel
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(de.unkrig.jdisasm:jdisasm)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
Janino compiles Java expressions, scripts and compilation units at run
time. The common compiler API supports both Janino and the JDK compiler.

%prep
%autosetup
rm -f janino/lib/*.jar
%pom_remove_plugin :nexus-staging-maven-plugin janino-parent
%pom_remove_plugin :maven-jarsigner-plugin janino-parent
%pom_remove_plugin :maven-source-plugin janino-parent
%pom_remove_plugin :maven-javadoc-plugin janino-parent
# Put both compiler providers on the test classpath as reactor dependencies.
%pom_xpath_remove '//pom:additionalClasspathElements' commons-compiler-tests
%pom_add_dep org.codehaus.janino:janino:%{version}:test commons-compiler-tests
%pom_add_dep org.codehaus.janino:commons-compiler-jdk:%{version}:test commons-compiler-tests
%mvn_package :commons-compiler-tests __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
