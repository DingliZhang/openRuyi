# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-stax-ex
Version:        2.1.0
Release:        %autorelease
Summary:        Streaming XML extensions for Jakarta Activation
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/jaxb-stax-ex
VCS:            git:https://github.com/eclipse-ee4j/jaxb-stax-ex.git
#!RemoteAsset:  sha256:e4241780478c837ead3adaa931f5d5cc4d4e22615e8439b3f9d37c8eff31f3c0
Source0:        https://codeload.github.com/eclipse-ee4j/jaxb-stax-ex/tar.gz/refs/tags/%{version}#/jaxb-stax-ex-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)

%description
This variant exposes jakarta.activation and jakarta.xml.bind types for
binary attachments in XML streams.

%prep
%autosetup -n jaxb-stax-ex-%{version}
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :buildnumber-maven-plugin
%pom_remove_plugin :glassfish-copyright-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_xpath_remove pom:Implementation-Build-Id
%pom_xpath_set pom:activation.version 2
%pom_xpath_set pom:xml.bind-api.version 4
%mvn_compat_version org.jvnet.staxex:stax-ex 2 %{version}

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
