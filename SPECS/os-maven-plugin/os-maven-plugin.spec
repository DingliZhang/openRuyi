# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond eclipse 0

Name:           os-maven-plugin
Version:        1.7.1
Release:        %autorelease
Summary:        Maven extension for detecting the host operating system and CPU
License:        Apache-2.0
URL:            https://github.com/trustin/os-maven-plugin
VCS:            git:https://github.com/trustin/os-maven-plugin.git
#!RemoteAsset:  sha256:466150d6475e4595c25c3030a2cd88b5064c593a32a7c0eb5bdb4cf752db5924
Source0:        https://codeload.github.com/trustin/os-maven-plugin/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
%if %{with eclipse}
BuildRequires:  mvn(org.eclipse:ui)
%endif

%description
This Maven extension exposes the operating system, architecture and native
classifier as project properties. It can also run as a Maven plugin.

%prep
%autosetup -n %{name}-%{name}-%{version}
rm -f .mvn/wrapper/maven-wrapper.jar
# The JDK release option also checks the public Java 8 API surface.
%pom_remove_plugin :animal-sniffer-maven-plugin
%if %{without eclipse}
# The Eclipse startup hook uses the IDE UI. The Maven extension uses Plexus.
%pom_remove_dep org.eclipse:ui
%pom_remove_plugin :maven-jar-plugin
rm src/main/java/kr/motd/maven/os/EclipseStartup.java src/main/resources/plugin.xml
%endif

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
