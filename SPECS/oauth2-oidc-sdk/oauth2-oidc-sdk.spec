# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream oauth-2.0-sdk-with-openid-connect-extensions
%global revision ba0e5543d0bf

Name:           oauth2-oidc-sdk
Version:        11.39.1
Release:        %autorelease
Summary:        Nimbus OAuth 2.0 and OpenID Connect SDK for Java
License:        Apache-2.0
URL:            https://bitbucket.org/connect2id/oauth-2.0-sdk-with-openid-connect-extensions
VCS:            git:https://bitbucket.org/connect2id/%{upstream}.git
#!RemoteAsset:  sha256:4001896ba7ae89b34539a51f34f4951f08fcc8826aa3d2905dd9a8b11da17acc
Source0:        https://bitbucket.org/connect2id/%{upstream}/get/%{version}.tar.gz#/%{name}-%{version}.tar.gz
# OpenSAML 4 uses java.time.Instant for assertion timestamps.
Patch2000:      2000-use-instant-for-opensaml-assertion-times.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(com.google.crypto.tink:tink)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.nimbusds:content-type)
BuildRequires:  mvn(com.nimbusds:lang-tag)
BuildRequires:  mvn(com.nimbusds:nimbus-jose-jwt)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(net.minidev:json-smart)
BuildRequires:  mvn(org.apache.santuario:xmlsec)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.cryptomator:siv-mode)
BuildRequires:  mvn(org.opensaml:opensaml-core) >= 4
BuildRequires:  mvn(org.opensaml:opensaml-saml-api)
BuildRequires:  mvn(org.opensaml:opensaml-saml-impl)

Recommends:     mvn(org.bouncycastle:bcpkix-jdk18on)
Recommends:     mvn(org.cryptomator:siv-mode)

%description
This SDK provides OAuth and OpenID Connect request, response and token
types, authorization server discovery and token introspection. It includes
both Java EE and Jakarta servlet integrations and the OpenSAML assertion
helpers.

%prep
%autosetup -p1 -n connect2id-%{upstream}-%{revision}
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

%files -f .mfiles
%doc README.md
%license COPYRIGHT.txt LICENSE.txt

%changelog
%autochangelog
