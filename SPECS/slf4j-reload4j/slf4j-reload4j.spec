# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           slf4j-reload4j
Version:        1.7.36
Release:        %autorelease
Summary:        SLF4J binding for reload4j
License:        MIT
URL:            https://www.slf4j.org/
VCS:            git:https://github.com/qos-ch/slf4j.git
#!RemoteAsset:  sha256:a2deaffa191c81abbf830d4060eb84129f31b9b3b945b7791344e8875b595286
Source0:        https://codeload.github.com/qos-ch/slf4j/tar.gz/refs/tags/v_%{version}#/slf4j-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# H2 requires the NOP binding before reload4j can run its JDBC tests.
# The JUL bridge is tested against the reload4j binding.
BuildOption(build):  -j -- -pl :slf4j-reload4j,:slf4j-log4j12,:jul-to-slf4j

BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-api::tests:)
BuildRequires:  mvn(org.slf4j:slf4j-parent:pom:)

%description
The reload4j binding sends SLF4J log messages to reload4j. It includes
the upstream Maven relocation POM for the previous Log4j 1.2 binding.

%package -n jul-to-slf4j
Summary:        Bridge from java.util.logging to SLF4J

%description -n jul-to-slf4j
This bridge forwards java.util.logging records to the SLF4J logging API.

%prep
%autosetup -n slf4j-v_%{version}
find . -name '*.jar' -delete
%pom_xpath_remove pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_xpath_set pom:properties/pom:required.jdk.version 8
%mvn_package :jul-to-slf4j jul-to-slf4j

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%files -n jul-to-slf4j -f .mfiles-jul-to-slf4j
%license LICENSE.txt

%changelog
%autochangelog
