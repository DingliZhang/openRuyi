# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           slf4j-bindings-1.7
Version:        1.7.36
Release:        %autorelease
Summary:        SLF4J logging bindings and bridges
License:        MIT
URL:            https://www.slf4j.org/
VCS:            git:https://github.com/qos-ch/slf4j.git
#!RemoteAsset:  sha256:a2deaffa191c81abbf830d4060eb84129f31b9b3b945b7791344e8875b595286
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
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-parent:pom:)

%description
SLF4J lets applications choose a logging backend at deployment time.

%package -n slf4j-jdk14
Summary:        SLF4J binding for java.util.logging

%description -n slf4j-jdk14
This binding routes SLF4J log records through the logging framework in the JDK.

%package -n slf4j-nop
Summary:        SLF4J binding that discards log messages

%description -n slf4j-nop
The NOP binding lets applications and Maven plugins silence SLF4J logging
without bringing another logging implementation into their class path.

%package -n slf4j-reload4j-1.7
Summary:        SLF4J binding for reload4j

%description -n slf4j-reload4j-1.7
The reload4j binding sends SLF4J log messages to reload4j. It includes
the upstream Maven relocation POM for the previous Log4j 1.2 binding.

%package -n jul-to-slf4j
Summary:        Bridge from java.util.logging to SLF4J

%description -n jul-to-slf4j
This bridge forwards java.util.logging records to the SLF4J logging API.

%package -n log4j-over-slf4j
Summary:        Bridge from the Log4j 1.2 API to SLF4J
License:        Apache-2.0

%description -n log4j-over-slf4j
This bridge routes calls from applications using the Log4j 1.2 API to SLF4J.

%prep
%autosetup -n slf4j-v_%{version}
find . -name '*.jar' -delete
%pom_xpath_remove pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_xpath_set pom:properties/pom:required.jdk.version 8
%pom_xpath_remove "pom:dependency[pom:scope='test']"

# Keep the system API and parent for the Maven toolchain.
%pom_xpath_remove "pom:modules/pom:module[not(.='slf4j-jdk14' or .='slf4j-nop' or .='slf4j-reload4j' or .='slf4j-log4j12' or .='jul-to-slf4j' or .='log4j-over-slf4j')]"
%mvn_package org.slf4j:slf4j-parent:pom: __noinstall

for module in slf4j-jdk14 slf4j-nop; do
    %mvn_package ":$module" "$module"
    %mvn_file ":$module" "slf4j-jdk14/$module"
done
for module in slf4j-reload4j slf4j-log4j12; do
    %mvn_package ":$module" slf4j-reload4j
    %mvn_file ":$module" "slf4j-reload4j-1.7/$module"
done
%mvn_package :jul-to-slf4j jul-to-slf4j
%mvn_file :jul-to-slf4j slf4j-reload4j-1.7/jul-to-slf4j
%mvn_package :log4j-over-slf4j log4j-over-slf4j
%mvn_file :log4j-over-slf4j %{name}/log4j-over-slf4j

%files -n slf4j-jdk14 -f .mfiles-slf4j-jdk14
%doc README.md
%license LICENSE.txt

%files -n slf4j-nop -f .mfiles-slf4j-nop
%license LICENSE.txt

%files -n slf4j-reload4j-1.7 -f .mfiles-slf4j-reload4j
%doc README.md
%license LICENSE.txt

%files -n jul-to-slf4j -f .mfiles-jul-to-slf4j
%license LICENSE.txt

%files -n log4j-over-slf4j -f .mfiles-log4j-over-slf4j
%license jcl-over-slf4j/LICENSE.txt

%changelog
%autochangelog
