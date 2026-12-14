# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jetty
Version:        9.4.58.v20250814
Release:        %autorelease
Summary:        HTTP server and libraries for the Java Servlet API
License:        EPL-1.0 OR Apache-2.0
URL:            https://jetty.org/
VCS:            git:https://github.com/jetty/jetty.project.git
#!RemoteAsset:  sha256:5c744522591f3803293295726aef045d0063de6ece32378f568cb7f0a08cbbfd
Source0:        https://codeload.github.com/jetty/jetty.project/tar.gz/refs/tags/jetty-%{version}#/jetty.project-jetty-%{version}.tar.gz
#!RemoteAsset:  sha256:2ff71bb69655c15257b64a8f60fafa03afdcddc63c427e5cc9bad6f013ae0728
Source1:        https://codeload.github.com/jetty/jetty.toolchain/tar.gz/refs/tags/jetty-artifact-remote-resources-1.2#/jetty.toolchain-jetty-artifact-remote-resources-1.2.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -f -- -Pci

BuildRequires:  maven-local
# Jetty 9 implements Servlet 3.1. Servlet 4 adds abstract methods to ServletContext.
BuildRequires:  mvn(com.sun.mail:javax.mail)
BuildRequires:  mvn(javax.servlet:javax.servlet-api:3.1.0)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Jetty provides an embeddable HTTP server for Java applications. The
libraries include HTTP parsing, network I/O, security, JMX management,
continuations, JSON utilities and XML configuration.

%package jndi
Summary:        Jetty JNDI naming service
Requires:       %{name} = %{version}-%{release}

%description jndi
Jetty naming contexts and JNDI support for Java components. The provider
is packaged separately because it registers a default initial context.

%prep
%autosetup -n jetty.project-jetty-%{version}
%pom_xpath_remove 'pom:project/pom:modules/pom:module[not(.="jetty-util" or .="jetty-util-ajax" or .="jetty-io" or .="jetty-http" or .="jetty-xml" or .="jetty-jmx" or .="jetty-server" or .="jetty-security" or .="jetty-continuation" or .="jetty-jndi")]'
%pom_xpath_remove 'pom:profile[pom:id="ci"]/pom:modules'
%pom_xpath_remove pom:build/pom:extensions

%pom_remove_dep org.testcontainers:testcontainers-bom
%pom_remove_dep org.infinispan:infinispan-bom
%pom_remove_dep org.junit:junit-bom
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :jetty-version-maven-plugin
%pom_remove_plugin :buildnumber-maven-plugin jetty-util
# The release tarball records the Git commit in the global PAX header.
%pom_xpath_inject pom:project/pom:properties '<buildNumber>8f1440587e9e4ae7db3d74cf205643f3d707148d</buildNumber>'
# Assembly packages the standalone distribution configuration ZIPs.
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-assembly-plugin jetty-jndi
# The naming classes use ContextHandler from jetty-server and the servlet
# API. No web application deployment classes are needed.
%pom_change_dep :jetty-webapp org.eclipse.jetty:jetty-server jetty-jndi
%pom_add_dep javax.servlet:javax.servlet-api:3.1.0:provided jetty-jndi
%pom_change_dep :javax.mail.glassfish com.sun.mail:javax.mail jetty-jndi
# The shaded HTTP artifact is a JMH benchmark runner.
%pom_remove_plugin :maven-shade-plugin jetty-http
# Remote Resources depends on Modello, which uses the Dependency Plugin.
# Copy the license bundle from the exact toolchain tag used by Jetty.
%pom_remove_plugin :maven-remote-resources-plugin
resources=jetty-toolchain-jetty-artifact-remote-resources-1.2/jetty-artifact-remote-resources/src/main/resources
tar -xf %{SOURCE1} "$resources"
for module in util util-ajax io http xml jmx server security continuation jndi; do
    dir="jetty-$module/src/main/resources"
    mkdir -p "$dir"
    cp -pr "$resources"/. "$dir/"
done
%mvn_package :jetty-jndi jndi

%files -f .mfiles
%doc README.md VERSION.txt
%license LICENSE NOTICE.txt

%files jndi -f .mfiles-jndi
%license LICENSE NOTICE.txt

%changelog
%autochangelog
