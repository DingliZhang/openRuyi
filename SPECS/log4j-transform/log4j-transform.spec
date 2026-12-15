# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           log4j-transform
Version:        0.2.0
Release:        %autorelease
Summary:        Log4j plugin cache transformer for the Maven Shade plugin
License:        Apache-2.0
URL:            https://github.com/apache/logging-log4j-transform
VCS:            git:https://github.com/apache/logging-log4j-transform.git
#!RemoteAsset:  sha256:31afca69f1da9c2862aa64ae5c5313743cee51c15532bab42877805122bd2ffc
Source0:        https://codeload.github.com/apache/logging-log4j-transform/tar.gz/refs/tags/rel/%{version}#/logging-log4j-transform-rel-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.osgi:osgi.annotation)

%description
The Log4j Maven Shade plugin extension combines the plugin metadata
from multiple libraries when assembling a Java archive.

%prep
%autosetup -n logging-log4j-transform-rel-%{version}
cp -a log4j-transform-maven-shade-plugin-extensions/{pom.xml,src} .
%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>org.apache.logging.log4j</groupId><version>%{version}</version>'
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_xpath_inject "pom:dependency[not(pom:version)]" '<version>any</version>'
%pom_remove_plugin :jacoco-maven-plugin

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
