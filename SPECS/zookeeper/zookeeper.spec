# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           zookeeper
Version:        3.10.0
Release:        %autorelease
Summary:        Apache ZooKeeper coordination service and Java client
License:        Apache-2.0
URL:            https://zookeeper.apache.org/
VCS:            git:https://github.com/apache/zookeeper.git
#!RemoteAsset:  sha256:9b4b02efc8456ceead22a7b7056ce889fc8081a2716c21eecdbae8d6066280bc
Source0:        https://codeload.github.com/apache/zookeeper/tar.gz/refs/tags/release-%{version}#/zookeeper-release-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmvngit.commit.id=9d27023d8673c990d4a39bd42756f621c0695ae8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.logback:logback-classic)
BuildRequires:  mvn(ch.qos.logback:logback-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(dnsjava:dnsjava)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-tcnative-boringssl-static)
BuildRequires:  mvn(io.netty:netty-transport-classes-epoll)
BuildRequires:  mvn(io.netty:netty-transport-native-epoll)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.yetus:audience-annotations)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:javacc-maven-plugin)
BuildRequires:  mvn(org.eclipse.jetty:jetty-client:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-bom:pom:)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server:12)
BuildRequires:  mvn(org.eclipse.jetty.ee10:jetty-ee10-bom:pom:)
BuildRequires:  mvn(org.eclipse.jetty.ee10:jetty-ee10-servlet)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-terminal)
BuildRequires:  mvn(org.apiguardian:apiguardian-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
# The upstream binary distribution supplies these runtime libraries.
# Keep the provided scopes in the installed Maven metadata.
Requires:       mvn(com.fasterxml.jackson.core:jackson-databind)
Requires:       mvn(commons-cli:commons-cli)
Requires:       mvn(io.dropwizard.metrics:metrics-core)
Requires:       mvn(jakarta.servlet:jakarta.servlet-api)
Requires:       mvn(org.eclipse.jetty:jetty-client:12)
Requires:       mvn(org.eclipse.jetty:jetty-server:12)
Requires:       mvn(org.eclipse.jetty.ee10:jetty-ee10-servlet)
Requires:       mvn(org.jline:jline-reader)
Requires:       mvn(org.jline:jline-terminal)
Requires:       mvn(org.xerial.snappy:snappy-java)

%description
ZooKeeper provides a hierarchical store for coordinating distributed
applications. This package contains the Java client, server and Jute
serialization libraries.

%prep
%autosetup -n zookeeper-release-%{version}
%pom_xpath_remove "pom:modules/pom:module[.!='zookeeper-jute' and .!='zookeeper-server']"
# The top-level executions attach release artifacts, run checks and collect
# SCM and host metadata. Keep plugin management and the Java build executions.
%pom_xpath_remove /pom:project/pom:build/pom:plugins
%pom_xpath_remove "pom:compilerArg[.='-Werror']"
# Only generate Java bindings for the protocol records.
%pom_xpath_remove "pom:execution[pom:id='generate-C-Jute']" zookeeper-jute
%pom_remove_plugin :spotbugs-maven-plugin zookeeper-jute
%pom_remove_plugin :maven-dependency-plugin zookeeper-server
%pom_remove_plugin :maven-jar-plugin zookeeper-server
# The classifier JAR contains only the native library for one architecture.
# Use the transport classes and let the system Netty package supply the JNI code.
%pom_xpath_remove "pom:dependency[pom:artifactId='netty-transport-native-epoll']/pom:classifier" zookeeper-server
%pom_add_dep io.netty:netty-transport-classes-epoll:any zookeeper-server '<optional>true</optional>'
%pom_xpath_set pom:properties/pom:slf4j.version 2
%pom_change_dep org.eclipse.jetty:jetty-client ::12 zookeeper-server
%pom_change_dep org.eclipse.jetty:jetty-server ::12 zookeeper-server
%pom_change_dep org.jline:jline :jline-reader:any:provided zookeeper-server
%pom_add_dep org.jline:jline-terminal:any:provided zookeeper-server

%mvn_package 'org.apache.zookeeper:zookeeper:jar:tests:' __default

%build -a
# Hadoop's ClientBaseWithFixes uses the upstream ZooKeeper test fixtures.
# ZKTestCase also uses MetricsUtils to read server metrics.
mkdir -p fixtures
classpath=zookeeper-server/target/classes:zookeeper-jute/target/classes
classpath="$classpath:$(build-classpath junit/junit-jupiter-api apiguardian-api/apiguardian-api hamcrest slf4j/slf4j-api-2)"
javac --release 17 -cp "$classpath" -d fixtures \
    zookeeper-server/src/test/java/org/apache/zookeeper/{ZKTestCase,TestableZooKeeper,metrics/MetricsUtils}.java
jar --create --file zookeeper-tests.jar -C fixtures .
%mvn_artifact org.apache.zookeeper:zookeeper:jar:tests:%{version} zookeeper-tests.jar

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
