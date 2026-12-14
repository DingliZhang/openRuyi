# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream oauth-2.0-sdk-with-openid-connect-extensions
%global revision bfa89440e06b

Name:           oauth2-oidc-sdk
Version:        11.28
Release:        %autorelease
Summary:        Nimbus OAuth 2.0 and OpenID Connect SDK for Java
License:        Apache-2.0
URL:            https://bitbucket.org/connect2id/%{upstream}
VCS:            git:https://bitbucket.org/connect2id/%{upstream}.git
#!RemoteAsset:  sha256:e186da7a0a888706abac8fdb55734a3d1b1a085eca9855073cdd0cace0cfcb05
Source0:        https://bitbucket.org/connect2id/%{upstream}/get/%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -f -- -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(com.google.crypto.tink:tink)
BuildRequires:  mvn(com.nimbusds:content-type)
BuildRequires:  mvn(com.nimbusds:lang-tag)
BuildRequires:  mvn(com.nimbusds:nimbus-jose-jwt)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(net.minidev:json-smart)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.cryptomator:siv-mode)

Recommends:     mvn(org.bouncycastle:bcpkix-jdk18on)
Recommends:     mvn(org.cryptomator:siv-mode)

%description
This SDK provides OAuth and OpenID Connect request, response and token
types, authorization server discovery and token introspection. It includes
both Java EE and Jakarta servlet integrations. The optional OpenSAML
assertion helpers are omitted.

%prep
%autosetup -n connect2id-%{upstream}-%{revision}
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :maven-deploy-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :buildnumber-maven-plugin
%pom_xpath_remove pom:manifestEntries/pom:Build-Date
%pom_xpath_set pom:manifestEntries/pom:Build-Number %{revision}
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_remove_plugin :jacoco-maven-plugin
%pom_xpath_remove pom:repositories

# Compile the default artifact once with javac. The extra classifier
# builds compile the same Java source tree for other target releases.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:dependencies"
%pom_xpath_remove "pom:execution[starts-with(pom:id,'jdk')]"

# Only this optional extension requires OpenSAML. The other four
# dependencies are version overrides for its transitive dependencies.
rm -r src/main/java/com/nimbusds/oauth2/sdk/assertions/saml2
%pom_xpath_remove "pom:dependency[pom:groupId='org.opensaml']"
%pom_remove_dep org.apache.santuario:xmlsec
%pom_remove_dep com.fasterxml.woodstox:woodstox-core
%pom_remove_dep com.google.guava:guava
%pom_remove_dep commons-codec:commons-codec

%files -f .mfiles
%doc README.md
%license COPYRIGHT.txt LICENSE.txt

%changelog
%autochangelog
