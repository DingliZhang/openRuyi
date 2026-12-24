# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jetty-9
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
# Handle explicitly typed WebSocket 1.1 message handlers.
Patch2000:      2000-support-typed-websocket-message-handlers.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Pci

BuildRequires:  java-devel
BuildRequires:  maven-local
# Jetty 9 implements Servlet 3.1. Servlet 4 adds abstract methods to ServletContext.
BuildRequires:  mvn(com.sun.mail:javax.mail)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api:3.1.0)
BuildRequires:  mvn(javax.transaction:javax.transaction-api)
BuildRequires:  mvn(javax.websocket:javax.websocket-api) >= 1.1
BuildRequires:  mvn(javax.websocket:javax.websocket-client-api) >= 1.1
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.tomcat:tomcat-jasper:9)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Jetty provides an embeddable HTTP server for Java applications. The
libraries include HTTP parsing, network I/O, security, JMX management,
servlets, web applications, client connections, URL rewriting and proxies.

%package jndi
Summary:        Jetty JNDI naming service
Requires:       %{name} = %{version}-%{release}

%description jndi
Jetty naming contexts and JNDI support for Java components. The provider
is packaged separately because it registers a default initial context.

%package plus
Summary:        Jetty annotations and Java EE resource integration
Requires:       mvn(javax.transaction:javax.transaction-api)

%description plus
Resource injection, annotation scanning and transaction integration for
web applications deployed to Jetty.

%package apache-jsp
Summary:        Jetty integration for the Apache Jasper JSP engine

%description apache-jsp
The Jetty JSP servlet and tag library scanner integrate Apache Jasper
with Jetty web applications. This package includes the JULI log adapter.

%package websocket
Summary:        Jetty WebSocket client and server

%description websocket
WebSocket clients, servlet integration and server implementations for
Jetty and the javax.websocket API.

%prep
%autosetup -n jetty.project-jetty-%{version} -p1
modules=(
    jetty-util jetty-util-ajax jetty-io jetty-http jetty-xml jetty-jmx jetty-server
    jetty-security jetty-continuation jetty-servlet jetty-webapp jetty-servlets
    jetty-rewrite jetty-client jetty-proxy jetty-jndi jetty-plus jetty-annotations
    jetty-websocket jetty-alpn jetty-http2 apache-jsp
)
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${modules[*]} ',concat(' ',.,' ')))]"
%pom_disable_module jetty-websocket-tests jetty-websocket
# SolrJ uses the HTTP/2 client transport. Include the JDK ALPN provider.
%pom_xpath_remove "pom:modules/pom:module[.!='jetty-alpn-client' and .!='jetty-alpn-java-client']" jetty-alpn
%pom_xpath_remove "pom:modules/pom:module[.='http2-server' or .='http2-alpn-tests']" jetty-http2
# Only the transport tests import Awaitility.
%pom_xpath_inject "pom:dependency[pom:artifactId='awaitility']" '<scope>test</scope>' jetty-http2/http2-http-client-transport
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
%pom_remove_plugin :maven-assembly-plugin jetty-jndi jetty-plus jetty-websocket/javax-websocket-server-impl
%pom_change_dep :javax.mail.glassfish com.sun.mail:javax.mail jetty-jndi
# Use Jasper directly. Tomcat already supplies the servlet and JSP schemas
# and registers its own ServletContainerInitializer for TLD discovery.
%pom_change_dep org.mortbay.jasper:apache-jsp org.apache.tomcat:tomcat-jasper:9 apache-jsp
%pom_remove_dep org.eclipse.jetty.toolchain:jetty-schemas apache-jsp
rm apache-jsp/src/main/resources/META-INF/services/javax.servlet.ServletContainerInitializer
%pom_xpath_set pom:Provide-Capability 'osgi.serviceloader;osgi.serviceloader=org.apache.juli.logging.Log' apache-jsp
# Only the default JAR contains the JULI logging service declared above.
%pom_xpath_remove "pom:execution[pom:id='nolog-jar']" apache-jsp
# Keep the normal client libraries and omit benchmark and standalone bundles.
%pom_remove_plugin :maven-shade-plugin jetty-http jetty-client jetty-websocket/websocket-client
%pom_remove_plugin :maven-dependency-plugin jetty-client
%pom_remove_dep org.awaitility:awaitility jetty-client
%pom_remove_plugin :maven-source-plugin jetty-plus
%pom_remove_plugin -r :maven-enforcer-plugin jetty-websocket
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" jetty-servlet jetty-websocket/websocket-{common,server,client}
# Remote Resources depends on Modello, which uses the Dependency Plugin.
# Copy the license bundle from the exact toolchain tag used by Jetty.
%pom_remove_plugin :maven-remote-resources-plugin
resources=jetty-toolchain-jetty-artifact-remote-resources-1.2/jetty-artifact-remote-resources/src/main/resources
tar -xf %{SOURCE1} "$resources"
for module in "${modules[@]}" \
    jetty-alpn/jetty-alpn-{,java-}client \
    jetty-http2/http2-{client,common,hpack,http-client-transport} \
    jetty-websocket/{websocket-{api,common,client,server,servlet},javax-websocket-{client,server}-impl}; do
    dir="$module/src/main/resources"
    mkdir -p "$dir"
    cp -pr "$resources"/. "$dir/"
done

%mvn_package :jetty-jndi jndi
%mvn_package :jetty-plus plus
%mvn_package :jetty-annotations plus
%mvn_package org.eclipse.jetty:apache-jsp apache-jsp
%mvn_package 'org.eclipse.jetty.websocket:*' websocket

%files -f .mfiles
%doc README.md VERSION.txt
%license LICENSE NOTICE.txt

%files jndi -f .mfiles-jndi
%license LICENSE NOTICE.txt

%files plus -f .mfiles-plus
%license LICENSE NOTICE.txt

%files apache-jsp -f .mfiles-apache-jsp
%license LICENSE NOTICE.txt

%files websocket -f .mfiles-websocket
%license LICENSE NOTICE.txt

%changelog
%autochangelog
