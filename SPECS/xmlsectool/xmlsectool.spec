# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           xmlsectool
Version:        3.0.0
Release:        %autorelease
Summary:        XML signature and validation library for OpenSAML 4
License:        Apache-2.0
URL:            https://codeberg.org/Shibboleth/xmlsectool
VCS:            git:https://codeberg.org/Shibboleth/xmlsectool.git
# The mirror and upstream tag both refer to 28bc7264618398a959a9d5bc391c328facf100b3.
#!RemoteAsset:  sha256:7ca85180434a2477b1678c63bfc5ed32a7a996d3999f48066a0c6dc81d69313e
Source0:        https://codeload.github.com/unofficial-shibboleth-mirror/xmlsectool/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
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
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(net.shibboleth.utilities:java-support)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.santuario:xmlsec)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.opensaml:opensaml-core)
BuildRequires:  mvn(org.opensaml:opensaml-security-api)
BuildRequires:  mvn(org.opensaml:opensaml-xmlsec-api)
BuildRequires:  mvn(org.opensaml:opensaml-xmlsec-impl)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
XMLSecTool checks XML documents and signs or verifies their contents.
This package supplies the Java library used by the pac4j SAML adapter.

%prep
%autosetup
%pom_remove_parent
%pom_xpath_remove pom:repositories
%pom_xpath_remove "pom:dependency[pom:scope='test']"
# The application selects the SLF4J backend and the Commons Logging bridge.
%pom_remove_dep :logback-classic
%pom_remove_dep :jcl-over-slf4j
%pom_change_dep :bcprov-jdk15on :bcprov-jdk18on
%pom_xpath_inject pom:properties '
    <slf4j.groupId>org.slf4j</slf4j.groupId>
    <spring.groupId>org.springframework</spring.groupId>
    <httpclient.groupId>org.apache.httpcomponents</httpclient.groupId>'
%pom_xpath_inject "pom:dependency[not(pom:version)]" '<version>any</version>'

%files -f .mfiles
%license doc/LICENSE.txt

%changelog
%autochangelog
