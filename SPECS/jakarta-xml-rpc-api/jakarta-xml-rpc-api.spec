# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-xml-rpc-api
Version:        1.1.4
Release:        %autorelease
Summary:        Java API for XML-based remote procedure calls
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/eclipse-ee4j/jax-rpc-api
VCS:            git:https://github.com/eclipse-ee4j/jax-rpc-api.git
#!RemoteAsset:  sha256:6663681f6e7e60bf87e6189f23d4e0b4e5e47f6cfd84b81abbdbd746ac673a29
Source0:        https://codeload.github.com/eclipse-ee4j/jax-rpc-api/tar.gz/refs/tags/%{version}#/jax-rpc-api-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.xml.soap:jakarta.xml.soap-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
The javax.xml.rpc interfaces define SOAP service discovery, remote calls,
type mapping and the message context used by enterprise beans.

%prep
%autosetup -n jax-rpc-api-%{version}
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%pom_disable_module spec
# Keep javax.xml.rpc as the exported package and use the Jakarta bundle ID.
%pom_xpath_set pom:bundle.symbolicName jakarta.xml.rpc-api api
%pom_change_dep jakarta.servlet:jakarta.servlet-api javax.servlet:javax.servlet-api:any:provided api
%pom_add_dep jakarta.xml.soap:jakarta.xml.soap-api api
%pom_xpath_remove pom:useDefaultManifestFile api
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:configuration" \
    '<archive><manifestFile>${project.build.outputDirectory}/META-INF/MANIFEST.MF</manifestFile></archive>' api
%pom_xpath_set pom:configuration/pom:source 8 api
%pom_xpath_set pom:configuration/pom:target 8 api

%files -f .mfiles
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
