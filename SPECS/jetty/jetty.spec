# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jetty12_version 12.0.32
%global modifier_version 1.0.13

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
#!RemoteAsset:  sha256:a6858ee7e8d11d0a3a09aa0b41cc5ed50fec0f468bf39fab88c559caa258eaae
Source2:        https://codeload.github.com/jetty/jetty.project/tar.gz/refs/tags/jetty-%{jetty12_version}#/jetty.project-jetty-%{jetty12_version}.tar.gz
#!RemoteAsset:  sha256:8ecb27e70a3ee94ed1adfb8cc5a7a7481c3d3c75d43d4a041f41f208ad20f71f
Source3:        https://codeload.github.com/jetty-project/jetty-modify-sources-maven-plugin/tar.gz/refs/tags/jetty-modify-sources-maven-plugin-%{modifier_version}#/jetty-modify-sources-maven-plugin-%{modifier_version}.tar.gz
Source4:        reactor-pom.xml
# Use the debug API common to SLF4J 1.7 and 2.x.
Patch0:         2000-use-common-slf4j-api.patch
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
BuildRequires:  mvn(javax.websocket:javax.websocket-api)
BuildRequires:  mvn(javax.websocket:javax.websocket-client-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.tomcat:tomcat-jasper)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.slf4j:slf4j-api)

# Generate Jetty 12 EE8 with the upstream Maven plugin and the Servlet 4 API.
BuildRequires:  mvn(com.github.javaparser:javaparser-core)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-filtering)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)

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

%global jetty9_version %{version}

%package -n jetty12
Version:        %{jetty12_version}
Summary:        Jetty 12 core server and EE8 servlet libraries
License:        EPL-2.0 OR Apache-2.0

%description -n jetty12
Jetty 12 provides an embeddable HTTP server and session management.
The EE8 modules support applications that use the javax.servlet API.

%prep
%setup -q -c -a 2 -a 3
mv jetty.project-jetty-%{jetty9_version} legacy
mv jetty.project-jetty-%{jetty12_version} current
mv jetty-modify-sources-maven-plugin-jetty-modify-sources-maven-plugin-%{modifier_version} modifier
cp %{SOURCE4} pom.xml
%patch -P 0 -p1

pushd legacy
modules=(
    jetty-util jetty-util-ajax jetty-io jetty-http jetty-xml jetty-jmx jetty-server
    jetty-security jetty-continuation jetty-servlet jetty-webapp jetty-servlets
    jetty-rewrite jetty-client jetty-proxy jetty-jndi jetty-plus jetty-annotations
    jetty-websocket apache-jsp
)
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${modules[*]} ',concat(' ',.,' ')))]"
%pom_disable_module jetty-websocket-tests jetty-websocket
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
%pom_change_dep org.mortbay.jasper:apache-jsp org.apache.tomcat:tomcat-jasper:any apache-jsp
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
    jetty-websocket/{websocket-{api,common,client,server,servlet},javax-websocket-{client,server}-impl}; do
    dir="$module/src/main/resources"
    mkdir -p "$dir"
    cp -pr "$resources"/. "$dir/"
done
popd
%mvn_package :jetty-jndi jndi
%mvn_package :jetty-plus plus
%mvn_package :jetty-annotations plus
%mvn_package org.eclipse.jetty:apache-jsp apache-jsp
%mvn_package 'org.eclipse.jetty.websocket:*' websocket

# Jetty generates the EE8 javax.servlet sources from its EE9 modules.
# Build its own source transformer first. The Hamcrest matchers are only
# referenced from the integration tests.
%pom_remove_dep org.hamcrest:hamcrest modifier
%pom_remove_plugin :maven-invoker-plugin modifier
# JavaParser 3.28 has a separate visitor for traditional Javadoc comments.
sed -i 's/JavadocComment/TraditionalJavadocComment/g' modifier/src/main/java/org/eclipse/jetty/toolchain/modifysources/ModifyEE9ToEE8.java

# Register the upstream ee9-to-ee8 Maven resource filter.
%pom_add_plugin org.eclipse.sisu:sisu-maven-plugin modifier '
  <executions>
    <execution><goals><goal>main-index</goal></goals></execution>
  </executions>'

pushd current
core=(jetty-{ee,http,io,jmx,security,server,session,util,util-ajax,xml})
ee8=(jetty-ee8-{nested,security,servlet,webapp})
%pom_xpath_remove "pom:project/pom:modules/pom:module[.!='jetty-core' and .!='jetty-ee8']"
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${core[*]} ',concat(' ',.,' ')))]" jetty-core
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${ee8[*]} ',concat(' ',.,' ')))]" jetty-ee8
%pom_xpath_remove pom:build/pom:extensions
# The selected core and EE8 libraries have no dependencies on these BOMs.
%pom_xpath_remove "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:scope='import']"
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :duplicate-finder-maven-plugin
%pom_remove_plugin :jetty-version-maven-plugin
%pom_remove_plugin :buildnumber-maven-plugin jetty-core/jetty-util
# Configuration ZIPs are only used by the standalone Jetty distribution.
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-shade-plugin jetty-core/jetty-http
# Maven still resolves the Surefire extension class path when tests are skipped.
%pom_remove_plugin -r :maven-surefire-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" jetty-core/jetty-session
# Use the commit recorded in the release archive and its modification time.
timestamp=$(stat -c %%Y VERSION.txt)000
%pom_xpath_inject pom:project/pom:properties "<buildNumber>f13f7f3ceda880938728d2378d201a661f2a9204</buildNumber><timestamp>$timestamp</timestamp>"
%pom_remove_plugin :maven-remote-resources-plugin
for dir in "${core[@]/#/jetty-core/}" "${ee8[@]/#/jetty-ee8/}"; do
    mkdir -p "$dir/src/main/resources/META-INF"
    cp -p LICENSE NOTICE.txt "$dir/src/main/resources/META-INF/"
done
%pom_xpath_set pom:ee9.module.path '${maven.multiModuleProjectDirectory}/current/jetty-ee9/${ee9.module}' jetty-ee8
%pom_change_dep org.eclipse.jetty.toolchain:jetty-servlet-api javax.servlet:javax.servlet-api:any jetty-ee8 jetty-ee8/jetty-ee8-nested
sed -i 's/requires transitive jetty.servlet.api;/requires transitive javax.servlet.api;/' \
    jetty-ee9/jetty-ee9-nested/src/main/java/module-info.java
popd

# Install only the Jetty libraries. The main package keeps Jetty 9 as
# the default for artifacts shared by the two incompatible server APIs.
%mvn_package :jetty-reactor __noinstall
%mvn_package :jetty-modify-sources-maven-plugin __noinstall
for module in project http io jmx security server util util-ajax xml; do
    %mvn_compat_version "org.eclipse.jetty:jetty-$module:*::%{jetty12_version}" 12 %{jetty12_version}
done
%mvn_package "org.eclipse.jetty:*:*::%{jetty12_version}" 12
%mvn_package 'org.eclipse.jetty.ee8:*' 12

%files -n jetty12 -f .mfiles-12
%doc current/README.md current/VERSION.txt
%license current/LICENSE current/NOTICE.txt

%files -f .mfiles
%doc legacy/README.md legacy/VERSION.txt
%license legacy/LICENSE legacy/NOTICE.txt

%files jndi -f .mfiles-jndi
%license legacy/LICENSE legacy/NOTICE.txt

%files plus -f .mfiles-plus
%license legacy/LICENSE legacy/NOTICE.txt

%files apache-jsp -f .mfiles-apache-jsp
%license legacy/LICENSE legacy/NOTICE.txt

%files websocket -f .mfiles-websocket
%license legacy/LICENSE legacy/NOTICE.txt

%changelog
%autochangelog
