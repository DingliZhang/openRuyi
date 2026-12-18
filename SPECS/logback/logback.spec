# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           logback
Version:        1.2.13
Release:        %autorelease
Summary:        Java logging framework for SLF4J
License:        EPL-1.0 OR LGPL-2.1-only
URL:            https://logback.qos.ch/
VCS:            git:https://github.com/qos-ch/logback.git
#!RemoteAsset:  sha256:afc92b1002225522c8c2fbc49ffce2fa8f7e70f84500defcc7ff1f4ced0e3410
Source0:        https://codeload.github.com/qos-ch/logback/tar.gz/refs/tags/v_%{version}#/%{name}-v_%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Use the same StackWalker snapshot for stack trace elements and declaring classes.
Patch2000:      2000-use-stackwalker-for-packaging-data.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  maven-local
BuildRequires:  mvn(com.sun.mail:javax.mail)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.janino:janino)
BuildRequires:  mvn(org.fusesource.jansi:jansi)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Logback Classic implements the SLF4J API with configurable loggers, filters
and appenders.

%package core
Summary:        Core classes for Logback

%description core
Logback Core provides layouts, encoders, configuration and appender support.

%prep
%autosetup -n %{name}-v_%{version} -p1
# Build the SLF4J backend without the Tomcat access logger or web site.
%pom_disable_module logback-access
%pom_disable_module logback-site
%pom_disable_module logback-examples
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :findbugs-maven-plugin
%pom_change_dep javax.mail:mail com.sun.mail:javax.mail . logback-core logback-classic
# Both Ant executions run integration tests during the package phase.
%pom_remove_plugin :maven-antrun-plugin logback-classic
%pom_xpath_remove "pom:execution[pom:id='bundle-test-jar']" logback-core logback-classic
sed -i 's/JavaSE-1.6/JavaSE-11/' logback-{core,classic}/pom.xml
%mvn_package :logback-core core

chmod a-x LICENSE.txt README.md

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%files core -f .mfiles-core
%license LICENSE.txt

%changelog
%autochangelog
