# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           pac4j
Version:        5.8.0
Release:        %autorelease
Summary:        Java web authentication and SAML integration with OpenSAML
License:        Apache-2.0
URL:            https://www.pac4j.org/
VCS:            git:https://github.com/pac4j/pac4j.git
#!RemoteAsset:  sha256:dfba0c415a1013813c16e76ee5296975cdb81575e9e57b1dc651975fad2120e9
Source0:        https://codeload.github.com/pac4j/pac4j/tar.gz/refs/tags/pac4j-parent-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(net.shibboleth.utilities:java-support)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.cryptacular:cryptacular)
BuildRequires:  mvn(org.opensaml:opensaml-core) >= 4
BuildRequires:  mvn(org.opensaml:opensaml-messaging-api)
BuildRequires:  mvn(org.opensaml:opensaml-messaging-impl)
BuildRequires:  mvn(org.opensaml:opensaml-profile-api)
BuildRequires:  mvn(org.opensaml:opensaml-profile-impl)
BuildRequires:  mvn(org.opensaml:opensaml-saml-api)
BuildRequires:  mvn(org.opensaml:opensaml-saml-impl)
BuildRequires:  mvn(org.opensaml:opensaml-security-api)
BuildRequires:  mvn(org.opensaml:opensaml-security-impl)
BuildRequires:  mvn(org.opensaml:opensaml-soap-api)
BuildRequires:  mvn(org.opensaml:opensaml-storage-impl)
BuildRequires:  mvn(org.opensaml:opensaml-xmlsec-api)
BuildRequires:  mvn(org.opensaml:opensaml-xmlsec-impl)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.springframework:spring-beans)
BuildRequires:  mvn(org.springframework:spring-core)
BuildRequires:  mvn(org.springframework:spring-orm)
BuildRequires:  mvn(xalan:xalan)

%description
The pac4j core API provides web contexts, credential extraction and
user profiles. Its OpenSAML adapter supplies SAML 2.0 authentication,
metadata, signature verification and replay protection. The optional
jBCrypt, Shiro and Spring Security password adapters and the Hazelcast
message store are omitted.

%prep
%autosetup -n pac4j-pac4j-parent-%{version}
%pom_remove_parent
%pom_xpath_remove "pom:module[.!='pac4j-core' and .!='pac4j-saml' and .!='pac4j-javaee']"
%pom_xpath_remove -r "pom:dependency[pom:scope='test']"
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId!='maven-compiler-plugin']"
%pom_remove_plugin :maven-javadoc-plugin pac4j-core
%pom_remove_plugin :maven-source-plugin pac4j-core
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" pac4j-core

# These independent adapters use optional third-party password encoders.
%pom_remove_dep :spring-security-crypto pac4j-core
%pom_remove_dep :shiro-core pac4j-core
%pom_remove_dep :jBCrypt pac4j-core
rm pac4j-core/src/main/java/org/pac4j/core/credentials/password/{JBCrypt,Shiro,SpringSecurity}PasswordEncoder.java
%pom_xpath_remove "pom:dependency[pom:artifactId='guava']/pom:optional" pac4j-core

saml=pac4j-saml
# The optional distributed SAML message store needs Hazelcast.
%pom_remove_dep :hazelcast "$saml"
find "$saml/src/main/java" -name 'HazelcastSAMLMessageStore*.java' -delete
%pom_xpath_remove pom:repositories "$saml"
# OpenSAML supplies XML security. Use direct imports of the HTTP and
# certificate libraries in place of the unused XMLSecTool dependency.
%pom_xpath_remove pom:dependencyManagement "$saml"
%pom_remove_dep :xmlsectool "$saml"
%pom_add_dep org.apache.httpcomponents:httpclient "$saml"
%pom_add_dep org.bouncycastle:bcprov-jdk18on "$saml"
%pom_add_dep org.apache.commons:commons-lang3 "$saml"
# Spring Core brings its own Commons Logging bridge.
%pom_remove_dep :jcl-over-slf4j "$saml"
# This override only applies to the retired Velocity 1.x dependency.
%pom_remove_dep commons-collections:commons-collections "$saml"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
