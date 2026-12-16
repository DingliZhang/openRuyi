# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-curator
Version:        5.7.1
Release:        %autorelease
Summary:        Apache Curator client libraries for ZooKeeper
License:        Apache-2.0
URL:            https://curator.apache.org/
VCS:            git:https://github.com/apache/curator.git
#!RemoteAsset:  sha256:1c520b2c7605ec3338809a7dbe08acacceecd1a13b65c26acec9d23f9b646f9c
Source0:        https://codeload.github.com/apache/curator/tar.gz/refs/tags/apache-curator-%{version}#/curator-apache-curator-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache:apache:pom:31)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
Provides:       bundled(guava)

%description
Apache Curator provides a ZooKeeper client, a high-level framework,
recipes for distributed coordination and libraries for service discovery
and asynchronous operations.

%prep
%autosetup -n curator-apache-curator-%{version}
# Omit the upstream build scan extension in offline builds.
rm -f .mvn/extensions.xml .mvn/wrapper/maven-wrapper.jar
%pom_xpath_remove "pom:modules/pom:module[starts-with(., 'curator-test-') or .='curator-examples' or .='curator-x-discovery-server']"
%pom_remove_plugin :clirr-maven-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-dependency-plugin
# Keep the upstream Guava relocation. Skip the second copy of each JAR
# attached for publication with the osgi classifier.
%pom_remove_plugin :maven-antrun-plugin
%pom_remove_plugin :build-helper-maven-plugin
cp -p %{_licensedir}/guava-32/LICENSE LICENSE.guava

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE.guava NOTICE

%changelog
%autochangelog
