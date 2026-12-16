# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           zookeeper-3.5
Version:        3.5.10
Release:        %autorelease
Summary:        Apache ZooKeeper 3.5 Java compatibility libraries
License:        Apache-2.0
URL:            https://zookeeper.apache.org/
VCS:            git:https://github.com/apache/zookeeper.git
#!RemoteAsset:  sha256:b45fce6af846e749c42bafafed26662bcdb84586d49f41e4129d4f7cc22c6e8d
Source0:        https://codeload.github.com/apache/zookeeper/tar.gz/refs/tags/release-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dgit.commit.id=a32c7183d42325b03e44a06aade6a0f16955bf13

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.googlecode.json-simple:json-simple)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport-native-epoll)
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.yetus:audience-annotations)
BuildRequires:  mvn(org.apache:apache:pom:18)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:javacc-maven-plugin)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet)
BuildRequires:  mvn(org.slf4j:slf4j-api)
Requires:       mvn(com.fasterxml.jackson.core:jackson-databind)
Requires:       mvn(com.googlecode.json-simple:json-simple)
Requires:       mvn(commons-cli:commons-cli)
Requires:       mvn(jline:jline)
Requires:       mvn(org.eclipse.jetty:jetty-server)
Requires:       mvn(org.eclipse.jetty:jetty-servlet)

%description
These ZooKeeper 3.5 libraries provide the Java client, server classes
and Jute protocol records used by Flink when shading ZooKeeper 3.5.
They install alongside the default ZooKeeper Java libraries.

%prep
%autosetup -n zookeeper-release-%{version}
# Build the Java client, server and wire protocol from this release.
# The distribution already supplies the service, scripts and native client.
%pom_xpath_remove "pom:modules/pom:module[.!='zookeeper-jute' and .!='zookeeper-server']"
# The top-level executions publish release artifacts and inspect a Git checkout.
%pom_xpath_remove /pom:project/pom:build/pom:plugins
%pom_xpath_remove "pom:compilerArg[.='-Werror']"
%pom_xpath_remove "pom:execution[pom:id='generate-C-Jute']" zookeeper-jute
%pom_remove_plugin :spotbugs-maven-plugin zookeeper-jute
%pom_remove_plugin :maven-dependency-plugin zookeeper-server
%pom_remove_plugin :maven-jar-plugin zookeeper-server
%pom_remove_plugin :properties-maven-plugin zookeeper-server

%mvn_compat_version org.apache.zookeeper: 3.5 %{version}

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
