# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           netty-3
Version:        3.10.6.Final
Release:        %autorelease
Summary:        Asynchronous event-driven network application framework
License:        Apache-2.0
URL:            https://netty.io/
VCS:            git:https://github.com/netty/netty.git
#!RemoteAsset:  sha256:28989bdbac3b2f2954d9ed2b1406ce06afcbea41bdf48c4b20d77f67c9080e72
Source0:        https://codeload.github.com/netty/netty/tar.gz/refs/tags/netty-%{version}#/netty-%{version}.tar.gz
# Use the system Netty SSL providers in Netty 3.
Patch2000:      2000-use-system-ssl-providers.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-tcnative)
BuildRequires:  mvn(javax.activation:javax.activation-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.eclipse.jetty.npn:npn-api)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.marshalling:jboss-marshalling)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.service.log)
BuildRequires:  mvn(org.osgi:org.osgi.util.tracker)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

Requires:       mvn(io.netty:netty-handler)
Requires:       mvn(io.netty:netty-tcnative)
Requires:       mvn(org.bouncycastle:bcpkix-jdk18on)

%description
This is the org.jboss.netty API used by applications that have not
migrated to the io.netty API. The native TLS transport uses the system
Netty OpenSSL engine.

%prep
%autosetup -p1 -n netty-netty-%{version}

# The old OpenSSL integration uses the removed tcnative 1.x BIO interface.
# Use Netty's current OpenSSL implementation with the host JNI transport.
%pom_xpath_remove "pom:dependency[pom:artifactId='netty-tcnative']/pom:classifier"
%pom_add_dep io.netty:netty-handler:any
%pom_add_dep io.netty:netty-buffer:any
%pom_add_dep io.netty:netty-common:any
%pom_change_dep org.apache.felix:org.osgi.core org.osgi:org.osgi.core
%pom_change_dep org.apache.felix:org.osgi.compendium org.osgi:org.osgi.service.log
%pom_add_dep org.osgi:org.osgi.util.tracker:any
%pom_change_dep javax.servlet:servlet-api javax.servlet:javax.servlet-api
%pom_change_dep javax.activation:activation javax.activation:javax.activation-api
%pom_change_dep org.bouncycastle:bcpkix-jdk15on org.bouncycastle:bcpkix-jdk18on
%pom_change_dep log4j:log4j ch.qos.reload4j:reload4j

# Bouncy Castle implements this utility without private JDK APIs.
rm src/main/java/org/jboss/netty/handler/ssl/util/OpenJdkSelfSignedCertGenerator.java

# Keep the upstream version source generation, using the release tag build.
%pom_xpath_remove pom:build/pom:extensions
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[not(pom:artifactId='maven-bundle-plugin' or pom:artifactId='maven-resources-plugin' or pom:artifactId='maven-antrun-plugin')]"
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-antrun-plugin']/pom:dependencies"
%pom_xpath_remove "pom:execution[pom:id='remove-examples']"
%pom_xpath_remove "pom:target/*[self::pom:exec or self::pom:if or self::pom:taskdef]"
%pom_xpath_inject pom:properties '<buildNumber>release</buildNumber>'

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
