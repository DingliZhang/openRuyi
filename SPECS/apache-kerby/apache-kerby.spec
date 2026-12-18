# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-kerby
Version:        2.1.2
Release:        %autorelease
Summary:        Apache Kerby Java Kerberos libraries and KDC
License:        Apache-2.0
URL:            https://directory.apache.org/kerby/
VCS:            git:https://github.com/apache/directory-kerby.git
#!RemoteAsset:  sha256:dd9d730c8ed0002ee4281084c60eb02086823f567d5415f3e65b14b5f70c9637
Source0:        https://codeload.github.com/apache/directory-kerby/tar.gz/refs/tags/kerby-all-%{version}#/directory-kerby-kerby-all-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -PskipBackends

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.nimbusds:nimbus-jose-jwt)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(org.apache:apache:pom:37)
BuildRequires:  mvn(org.jboss.xnio:xnio-api)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-terminal)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Apache Kerby implements Kerberos in Java. It provides a client, a server,
administration and cryptography libraries, a JSON identity backend and an
embeddable key distribution center.

%prep
%autosetup -n directory-kerby-kerby-all-%{version}
%pom_xpath_set pom:parent/pom:version 37
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :modernizer-maven-plugin
%pom_remove_plugin :cyclonedx-maven-plugin

# Omit test projects, command-line distributions and shaded aggregates.
for module in kerby-kdc-test benchmark kerby-tool kerby-dist; do
    %pom_disable_module "$module"
done
for module in kerb-identity-test kerb-kdc-test integration-test integration-test-gss kerb-client-api-all kerb-server-api-all; do
    %pom_disable_module "$module" kerby-kerb
done
# The dist-only server aggregate pulls in kerb-admin and its dependencies.
%pom_xpath_set "pom:dependency/pom:artifactId[.='kerb-server-api-all']" kerb-admin kerby-kdc

# Use the reader and terminal modules directly instead of the shaded JLine JAR.
%pom_change_dep org.jline:jline :jline-reader kerby-kerb/kerb-admin
%pom_add_dep org.jline:jline-terminal:any kerby-kerb/kerb-admin

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
