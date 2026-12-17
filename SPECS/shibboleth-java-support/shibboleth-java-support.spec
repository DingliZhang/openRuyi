# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           shibboleth-java-support
Version:        7.5.2
Release:        %autorelease
Summary:        Shared Java utilities for Shibboleth and OpenSAML
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://codeberg.org/Shibboleth/java-support
VCS:            git:https://codeberg.org/Shibboleth/java-support.git
# The mirror tag matches the upstream Codeberg tree.
#!RemoteAsset:  sha256:336f4867292b8690175d16add76d9bd4dfce1b9d58fae99305cf35fd01e71cdc
Source0:        https://codeload.github.com/unofficial-shibboleth-mirror/java-support/tar.gz/refs/tags/%{version}#/java-support-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Delegate Servlet 3.1 and Servlet 4.0 operations to the current request or response.
Patch2001:      2001-forward-servlet-api-calls.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.beust:jcommander)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Common XML, HTTP, security, component lifecycle and collection utilities
for Shibboleth applications and the OpenSAML libraries.

%prep
%autosetup -p1 -n java-support-%{version}
%pom_remove_parent
%pom_xpath_remove pom:repositories
%pom_xpath_remove "pom:dependency[pom:scope='test' or pom:groupId='ch.qos.logback']"
%pom_xpath_inject "pom:dependency[not(pom:version)]" '<version>any</version>'
%pom_add_dep org.slf4j:slf4j-api
%pom_change_dep :bcprov-jdk15on :bcprov-jdk18on
%pom_change_dep :bcpkix-jdk15on :bcpkix-jdk18on

support=src/main/java/net/shibboleth/utilities/java/support
# Velocity 2 uses SLF4J directly and no longer provides the LogChute API.
%pom_change_dep org.apache.velocity:velocity :velocity-engine-core
rm "$support/velocity/SLF4JLogChute.java"

# The distribution HTTP client has no optional cache module.
%pom_remove_dep :httpclient-cache
rm "$support"/httpclient/{File,InMemory}CachingHttpClientBuilder.java

%files -f .mfiles
%license doc/LICENSE.txt doc/NOTICE.txt doc/OWASP-LICENSE.txt

%changelog
%autochangelog
