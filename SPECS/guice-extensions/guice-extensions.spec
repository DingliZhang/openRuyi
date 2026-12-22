# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           guice-extensions
Version:        6.0.0
Release:        %autorelease
Summary:        Integration modules for Guice
License:        Apache-2.0
URL:            https://github.com/google/guice
VCS:            git:https://github.com/google/guice.git
#!RemoteAsset:  sha256:1f7b91a7c27ac7d21b1169c3802ef8f482c2aa39122655ddc4772454d55b46d5
Source0:        https://codeload.github.com/google/guice/tar.gz/refs/tags/%{version}#/guice-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  extensions/pom.xml
BuildOption(build):  -pl
BuildOption(build):  assistedinject,grapher,jmx,jndi,servlet,throwingproviders
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(com.google.inject:guice-parent:pom:)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
The Guice extensions integrate dependency injection with servlet
applications, JMX and JNDI, and provide assisted injection, graph
visualization and exception-aware providers.

%prep
%autosetup -n guice-%{version}
# Maven itself depends on Guice. Use its packaged core and parent for
# all extensions so this build never replaces the toolchain's injector.
%pom_xpath_inject 'pom:project/pom:parent' '<relativePath/>' extensions
%pom_remove_plugin :animal-sniffer-maven-plugin extensions
%pom_remove_plugin :maven-source-plugin extensions
%pom_remove_plugin :maven-javadoc-plugin extensions
%pom_change_dep javax.servlet:servlet-api javax.servlet:javax.servlet-api:any:provided extensions/servlet
# The packaged core does not install a tests classifier.
%pom_xpath_remove 'pom:dependency[pom:classifier="tests"]' extensions

%files -f .mfiles
%doc README.md
%license COPYING

%changelog
%autochangelog
