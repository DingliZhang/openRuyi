# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           shibboleth-java-support
Version:        8.4.2
Release:        %autorelease
Summary:        Shared Java utilities for Shibboleth and OpenSAML
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://codeberg.org/Shibboleth/java-support
VCS:            git:https://codeberg.org/Shibboleth/java-support.git
# The public GitHub mirror stops at 8.3.1. Apply the upstream source
# delta through 8.4.2 until the release archive is available to builders.
#!RemoteAsset:  sha256:56bf18c5d34f30269923a16988df2ebbf62901e1c14c4a58025da94623f587b9
Source0:        https://codeload.github.com/unofficial-shibboleth-mirror/java-support/tar.gz/refs/tags/8.3.1#/java-support-8.3.1.tar.gz
# https://codeberg.org/Shibboleth/java-support/compare/8.3.1...8.4.2
Patch1000:      1000-import-upstream-java-support-8.4.2.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.beust:jcommander)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient-cache)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Common XML, HTTP, security, component lifecycle and collection utilities
for Shibboleth applications and the OpenSAML libraries.

%prep
%autosetup -n java-support-8.3.1 -N
# Match the normalized context of the upstream diff.
find src -type f -name '*.java' -exec sed -i 's/[[:blank:]]*$//' {} +
sed -i 's/[[:blank:]]*$//' pom.xml
%autopatch -p1
%pom_remove_parent
%pom_xpath_remove pom:profiles
%pom_xpath_remove "pom:dependency[pom:scope='test' or pom:groupId='ch.qos.logback']"
%pom_xpath_inject pom:properties '<slf4j.groupId>org.slf4j</slf4j.groupId>'
%pom_xpath_inject "pom:dependency[not(pom:version)]" '<version>any</version>'

%files -f .mfiles
%license doc/LICENSE.txt doc/NOTICE.txt doc/OWASP-LICENSE.txt

%changelog
%autochangelog
