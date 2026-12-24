# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-stax-ex-1
Version:        1.8.3
Release:        %autorelease
Summary:        Streaming XML extensions for binary data
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/jaxb-stax-ex
VCS:            git:https://github.com/eclipse-ee4j/jaxb-stax-ex.git
#!RemoteAsset:  sha256:f0e34d8421419c5f33ff0be3086e89c3a05eac7bcf2983b0f45092b64d48890c
Source0:        https://codeload.github.com/eclipse-ee4j/jaxb-stax-ex/tar.gz/refs/tags/%{version}#/jaxb-stax-ex-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
# Activation is provided by the container in the old POM, but the Java
# module descriptor requires it transitively on the module path.
Requires:       mvn(jakarta.activation:jakarta.activation-api)

%description
StAX-Ex extends the streaming API for XML with support for binary data
and optimized handling of attachments.

%prep
%autosetup -n jaxb-stax-ex-%{version}
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :buildnumber-maven-plugin
%pom_remove_plugin :glassfish-copyright-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_xpath_remove pom:Implementation-Build-Id

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
