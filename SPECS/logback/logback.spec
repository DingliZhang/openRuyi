# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           logback
Version:        1.6.10
Release:        %autorelease
Summary:        Java logging framework for SLF4J
License:        EPL-1.0 OR LGPL-2.1-only
URL:            https://logback.qos.ch/
VCS:            git:https://github.com/qos-ch/logback.git
#!RemoteAsset:  sha256:a8e4fa7b8d21bbeaca8bb859b924c3a4ca1d26dcfccbc74e6137a11e8f8f67c6
Source0:        https://codeload.github.com/qos-ch/logback/tar.gz/refs/tags/v_%{version}#/%{name}-v_%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  .,logback-core,logback-classic

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.mail:jakarta.mail-api)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.fusesource.jansi:jansi)
BuildRequires:  mvn(org.jline:jansi-core)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.tukaani:xz)

%description
Logback Classic implements the SLF4J API with configurable loggers, filters
and appenders.

%package core
Summary:        Core classes for Logback

%description core
Logback Core provides layouts, encoders, configuration and appender support.

%prep
%autosetup -n %{name}-v_%{version}
%pom_xpath_set pom:properties/pom:slf4j.version 2
%pom_xpath_set pom:properties/pom:jakarta.activation.version 2
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :central-publishing-maven-plugin
# Both Ant executions run integration tests during the package phase.
%pom_remove_plugin :maven-antrun-plugin logback-classic
%pom_xpath_remove "pom:execution[pom:id='bundle-test-jar']" logback-core logback-classic
%mvn_package :logback-core core

chmod a-x LICENSE.txt README.md

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%files core -f .mfiles-core
%license LICENSE.txt

%changelog
%autochangelog
