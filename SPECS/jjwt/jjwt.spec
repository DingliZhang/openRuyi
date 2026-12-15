# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jjwt
Version:        0.12.6
Release:        %autorelease
Summary:        Java library for JSON Web Tokens
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/jwtk/jjwt
VCS:            git:https://github.com/jwtk/jjwt.git
#!RemoteAsset:  sha256:1023282268572528d0f35b24b226fc26e022e584ad53f2d9ac115c835caa9280
Source0:        https://codeload.github.com/jwtk/jjwt/tar.gz/refs/tags/%{version}#/jjwt-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
JJWT provides Java APIs for creating, signing, encrypting and parsing JSON
Web Tokens. This package includes the API, its implementation and the Jackson
JSON serializer and deserializer.

%prep
%autosetup
# Disambiguate the JavaType constructor with Jackson 2.21, following upstream.
# https://github.com/jwtk/jjwt/commit/39ad690299f6bb2ed96c32aeffdec4abd657942b
sed -i 's/super(null, null)/super((com.fasterxml.jackson.databind.JavaType) null, null)/' \
    extensions/jackson/src/main/java/io/jsonwebtoken/jackson/io/JacksonDeserializer.java

# Use Jackson as the JSON provider and omit the legacy aggregate artifact.
%pom_disable_module tdjar
%pom_disable_module gson extensions
%pom_disable_module orgjson extensions

# The Groovy sources and dependencies are only used by tests.
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']" . impl
%pom_remove_plugin :gmavenplus-plugin
%pom_remove_plugin :maven-failsafe-plugin
%pom_remove_plugin :clover-maven-plugin
%pom_remove_plugin :coveralls-maven-plugin

# Omit release staging, comparisons with previous releases and the
# deprecated Jackson classifier that duplicates the pre-0.11 namespace.
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :japicmp-maven-plugin api extensions/jackson
%pom_remove_plugin :maven-shade-plugin extensions/jackson

%files -f .mfiles
%doc README.adoc CHANGELOG.md
%license LICENSE NOTICE.md

%changelog
%autochangelog
