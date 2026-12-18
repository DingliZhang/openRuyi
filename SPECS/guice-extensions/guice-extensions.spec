# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           guice-extensions
Version:        5.1.0
Release:        %autorelease
Summary:        Integration modules for Guice
License:        Apache-2.0
URL:            https://github.com/google/guice
VCS:            git:https://github.com/google/guice.git
#!RemoteAsset:  sha256:56c5cbaa160fc9e754b8d2d93b8d8584c8468726e6b16075a6d8a0f6c61fad25
Source0:        https://codeload.github.com/google/guice/tar.gz/refs/tags/%{version}#/guice-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Handle canonical names of nested annotation types in Guice 5.1.
Patch2000:      2000-use-canonical-names-for-nested-annotations.patch

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  extensions/pom.xml
BuildOption(build):  -pl
BuildOption(build):  assistedinject,grapher,jmx,jndi,servlet,throwingproviders
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava-testlib)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(com.google.inject:guice-parent:pom:)
BuildRequires:  mvn(com.google.truth:truth)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.easymock:easymock)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
The Guice extensions integrate dependency injection with servlet
applications, JMX and JNDI, and provide assisted injection, graph
visualization and exception-aware providers.

%prep
%autosetup -p1 -n guice-%{version}
# Maven itself depends on Guice. Use its packaged core and parent for
# all extensions so this build never replaces the toolchain's injector.
%pom_xpath_inject 'pom:project/pom:parent' '<relativePath/>' extensions
%pom_remove_plugin :animal-sniffer-maven-plugin extensions
%pom_remove_plugin :maven-source-plugin extensions
%pom_remove_plugin :maven-javadoc-plugin extensions
%pom_change_dep javax.servlet:servlet-api javax.servlet:javax.servlet-api:any:provided extensions/servlet
# Recompile the shared assertions from the matching release. The core
# package does not publish its tests classifier.
%pom_xpath_remove 'pom:dependency[pom:classifier="tests"]' extensions
%pom_add_dep com.google.truth:truth::test extensions/servlet
for module in assistedinject servlet throwingproviders; do
    install -Dpm 0644 core/test/com/google/inject/Asserts.java \
        extensions/$module/test/com/google/inject/Asserts.java
done

# Servlet 4 checks the response type before dispatch. Supply Guice's
# existing HTTP response fixture in the filter and continuation tests.
sed -i 's/doFilter(request, null, filterChain)/doFilter(request, ServletTestUtils.newFakeHttpServletResponse(), filterChain)/g' \
    extensions/servlet/test/com/google/inject/servlet/{ServletTest,ContinuingRequestIntegrationTest}.java

%files -f .mfiles
%doc README.md
%license COPYING

%changelog
%autochangelog
