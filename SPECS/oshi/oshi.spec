# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           oshi
Version:        6.12.0
Release:        %autorelease
Summary:        Operating system and hardware information for Java
License:        MIT
URL:            https://www.oshi.ooo/
VCS:            git:https://github.com/oshi/oshi.git
#!RemoteAsset:  sha256:a5483b8d86efbe5463830c6172d365a5510c0ec6fc067e6f1c64e3b25f18aa89
Source0:        https://codeload.github.com/oshi/%{name}/tar.gz/refs/tags/%{name}-parent-%{version}#/%{name}-parent-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(net.java.dev.jna:jna-platform)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
OSHI reports processor, memory, disk, network and operating system data
from Java. This package contains the shared API and JNA implementation.

%prep
%autosetup -n %{name}-%{name}-parent-%{version}
# Export each bundle's own packages. A wildcard Export-Package also copies
# oshi-common into oshi-core, creating duplicate classes on the module path.
sed -i 's/Export-Package: oshi\.\*;-noimport:=true;-split-package:=merge-first/-exportcontents: oshi.*/' pom.xml
# The Maven profiler only collects build timings.
rm .mvn/extensions.xml
# The JNA implementation uses the common API. Other profiles add alternative
# backends, a repackaged Java 11 library, benchmarks and a distribution.
%pom_disable_module oshi-demo
%pom_xpath_remove "pom:profile[pom:id='java11']/pom:modules"
%pom_xpath_remove "pom:profile[pom:id='java25']"

# Windows sensor support probes this optional provider through reflection.
%pom_remove_dep io.github.pandalxb:jLibreHardwareMonitor oshi-core
# The upstream OSGi metadata supports SLF4J 1.7 through 2.x.
%pom_xpath_set pom:properties/pom:slf4j.version any
%pom_xpath_remove -r "pom:dependency[pom:scope='test']"
%pom_remove_plugin :git-commit-id-maven-plugin
%pom_xpath_remove pom:Git-Revision
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :junit-platform-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :sortpom-maven-plugin
%pom_remove_plugin -r :forbiddenapis
%pom_xpath_remove "pom:dependency[pom:artifactId='restrict-imports-enforcer-rule']"
%pom_xpath_remove "pom:execution[pom:id='ban-transitive-imports']"

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
