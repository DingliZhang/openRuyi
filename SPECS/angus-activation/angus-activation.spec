# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           angus-activation
Version:        2.0.3
Release:        %autorelease
Summary:        Eclipse Angus implementation of Jakarta Activation
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/angus-activation
VCS:            git:https://github.com/eclipse-ee4j/angus-activation.git
#!RemoteAsset:  sha256:c01384994440c2f5828c1c7a785a8d169742cf8770765dd81bbe12f39e4a9908
Source0:        https://codeload.github.com/eclipse-ee4j/angus-activation/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# The documentation module unpacks upstream sources classifiers. Build
# the registry and its examples directly from the release tree.
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -DskipSBOM
BuildOption(build):  -pl
BuildOption(build):  activation-registry,demo
BuildOption(build):  -am

BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)
BuildRequires:  mvn(org.graalvm.sdk:graal-sdk)

%description
Eclipse Angus provides the mailcap and MIME type registry implementations
for Jakarta Activation. It supports the Java service loader, OSGi and
GraalVM Native Image.

%prep
%autosetup
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :buildnumber-maven-plugin
%pom_remove_plugin :glassfish-copyright-maven-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :maven-source-plugin activation-registry
%pom_xpath_remove pom:Implementation-Build-Id
%pom_xpath_set pom:activation-api.version 2
%mvn_package :angus-activation-demo __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
