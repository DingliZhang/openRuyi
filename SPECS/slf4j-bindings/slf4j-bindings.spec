# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           slf4j-bindings
Version:        2.0.20
Release:        %autorelease
Summary:        SLF4J 2 provider for reload4j
License:        MIT
URL:            https://www.slf4j.org/
VCS:            git:https://github.com/qos-ch/slf4j.git
#!RemoteAsset:  sha256:843a728aace3c454e08bb1574c470a06551256e6f0389ced7bc520740d9667e9
Source0:        https://codeload.github.com/qos-ch/slf4j/tar.gz/refs/tags/v_%{version}#/slf4j-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
SLF4J bindings connect the logging API to a logging backend.

%package -n slf4j-reload4j
Summary:        SLF4J 2 provider for reload4j

%description -n slf4j-reload4j
This provider routes SLF4J 2 log messages to reload4j through the SLF4J
service provider interface.

%prep
%autosetup -n slf4j-v_%{version}
find . -name '*.jar' -delete
%pom_remove_plugin :central-publishing-maven-plugin
%pom_xpath_remove pom:extensions parent
%pom_remove_plugin :maven-source-plugin parent
%pom_xpath_remove "pom:dependency[pom:scope='test']" parent
%pom_xpath_remove "pom:modules/pom:module[.!='slf4j-reload4j']"
%pom_xpath_remove "pom:dependency[pom:scope='test']" slf4j-reload4j
%mvn_package org.slf4j:slf4j-bom __noinstall
# The SLF4J 2 API and bridges are already built by the bootstrap package.
%mvn_compat_version "org.slf4j:slf4j-reload4j" 2 %{version}

%files -n slf4j-reload4j -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
