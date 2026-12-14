# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global slf4j1_version 1.7.36
%global slf4j2_version 2.0.17

Name:           slf4j-bindings
Version:        %{slf4j1_version}
Release:        %autorelease
Summary:        SLF4J logging bindings and bridges
License:        MIT
URL:            https://www.slf4j.org/
VCS:            git:https://github.com/qos-ch/slf4j.git
#!RemoteAsset:  sha256:a2deaffa191c81abbf830d4060eb84129f31b9b3b945b7791344e8875b595286
Source0:        https://codeload.github.com/qos-ch/slf4j/tar.gz/refs/tags/v_%{slf4j1_version}#/slf4j-%{slf4j1_version}.tar.gz
#!RemoteAsset:  sha256:5df6cd5ba67fe4d874e6b6a10b67431efc8c56442a4dfda0a4c814fe007cc2a9
Source1:        https://codeload.github.com/qos-ch/slf4j/tar.gz/refs/tags/v_%{slf4j2_version}#/slf4j-%{slf4j2_version}.tar.gz
Source2:        reactor-pom.xml
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -f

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

%package -n slf4j2
Version:        %{slf4j2_version}
Summary:        SLF4J 2 logging API and JUL and Commons Logging bridges
License:        MIT AND Apache-2.0

%description -n slf4j2
The SLF4J 2 API discovers providers through ServiceLoader. Its bridges
forward java.util.logging and Commons Logging messages to SLF4J 2.

%package -n slf4j2-reload4j
Version:        %{slf4j2_version}
Summary:        SLF4J 2 provider for reload4j

%description -n slf4j2-reload4j
This provider routes SLF4J 2 log messages to reload4j through the SLF4J
service provider interface.

%package -n slf4j-reload4j
Summary:        SLF4J binding for reload4j

%description -n slf4j-reload4j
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
%setup -q -c -a 1
mv slf4j-v_%{slf4j1_version} legacy
mv slf4j-v_%{slf4j2_version} current
cp -p %{SOURCE2} pom.xml
cp -p current/jcl-over-slf4j/LICENSE.txt LICENSE-jcl.txt
find . -name '*.jar' -delete
%pom_xpath_remove pom:extensions legacy current/parent
%pom_remove_plugin :maven-source-plugin legacy current/parent
%pom_xpath_set pom:properties/pom:required.jdk.version 8 legacy
%pom_xpath_remove "pom:dependency[pom:scope='test']" legacy current/parent

# Keep the system API and parent for the Maven toolchain.
%pom_xpath_remove "pom:modules/pom:module[not(.='slf4j-jdk14' or .='slf4j-nop' or .='slf4j-reload4j' or .='slf4j-log4j12' or .='jul-to-slf4j' or .='log4j-over-slf4j')]" legacy
%pom_xpath_remove "pom:modules/pom:module[not(.='parent' or .='slf4j-api' or .='jul-to-slf4j' or .='jcl-over-slf4j' or .='slf4j-reload4j')]" current
%pom_xpath_remove "pom:dependency[pom:scope='test']" current/slf4j-reload4j
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" current/slf4j-api
%mvn_package :slf4j-reactor __noinstall
%mvn_package org.slf4j:slf4j-parent:pom::%{slf4j1_version} __noinstall

for module in slf4j-jdk14 slf4j-nop; do
    %mvn_package ":$module" "$module"
    %mvn_file ":$module" "slf4j-jdk14/$module"
done
for module in slf4j-reload4j slf4j-log4j12; do
    %mvn_package ":$module:*::%{slf4j1_version}" slf4j-reload4j
    %mvn_file ":$module:*::%{slf4j1_version}" "slf4j-reload4j/$module"
done
%mvn_package :jul-to-slf4j:*::%{slf4j1_version} jul-to-slf4j
%mvn_file :jul-to-slf4j:*::%{slf4j1_version} slf4j-reload4j/jul-to-slf4j
%mvn_package :log4j-over-slf4j log4j-over-slf4j
%mvn_file :log4j-over-slf4j slf4j-bindings/log4j-over-slf4j

# The provider interface changed between 1.7 and 2.
for module in slf4j-bom slf4j-parent slf4j-api jcl-over-slf4j jul-to-slf4j slf4j-reload4j; do
    %mvn_compat_version "org.slf4j:$module:*::%{slf4j2_version}" 2 %{slf4j2_version}
done
%mvn_package org.slf4j:slf4j-reload4j:*::%{slf4j2_version} slf4j2-reload4j
%mvn_package "org.slf4j:*:*::%{slf4j2_version}" slf4j2

%files -n slf4j-jdk14 -f .mfiles-slf4j-jdk14
%doc legacy/README.md
%license legacy/LICENSE.txt

%files -n slf4j-nop -f .mfiles-slf4j-nop
%license legacy/LICENSE.txt

%files -n slf4j2 -f .mfiles-slf4j2
%doc current/README.md
%license current/LICENSE.txt LICENSE-jcl.txt

%files -n slf4j2-reload4j -f .mfiles-slf4j2-reload4j
%license current/LICENSE.txt

%files -n slf4j-reload4j -f .mfiles-slf4j-reload4j
%doc legacy/README.md
%license legacy/LICENSE.txt

%files -n jul-to-slf4j -f .mfiles-jul-to-slf4j
%license legacy/LICENSE.txt

%files -n log4j-over-slf4j -f .mfiles-log4j-over-slf4j
%license legacy/jcl-over-slf4j/LICENSE.txt

%changelog
%autochangelog
