# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           istack-commons-3
Version:        3.0.12
Release:        %autorelease
Summary:        Common runtime utilities for JAXB and JAX-WS
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/jaxb-istack-commons
VCS:            git:https://github.com/eclipse-ee4j/jaxb-istack-commons.git
#!RemoteAsset:  sha256:cc7b8c2e0322db3a460e9fb14413a185fbd203ed5735462ef481fa9876104f55
Source0:        https://codeload.github.com/eclipse-ee4j/jaxb-istack-commons/tar.gz/refs/tags/%{version}#/jaxb-istack-commons-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM
BuildOption(build):  -f
BuildOption(build):  istack-commons/pom.xml
BuildOption(build):  -pl
BuildOption(build):  runtime
BuildOption(build):  -am

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)

%description
Shared annotations, localization, logging and XML utilities for JAXB 2.

%prep
%autosetup -n jaxb-istack-commons-%{version}
# Maven resolves lifecycle plugins before applying the test skip flag.
%pom_remove_plugin :maven-failsafe-plugin istack-commons/runtime
%pom_remove_plugin :maven-enforcer-plugin istack-commons
%pom_remove_plugin :buildnumber-maven-plugin istack-commons
%pom_remove_plugin :glassfish-copyright-maven-plugin istack-commons
%pom_remove_plugin :maven-source-plugin istack-commons
%pom_remove_plugin :spotbugs-maven-plugin istack-commons
%pom_xpath_remove pom:Implementation-Build-Id istack-commons

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
