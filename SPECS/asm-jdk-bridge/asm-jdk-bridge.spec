# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           asm-jdk-bridge
Version:        0.0.14
Release:        %autorelease
Summary:        Adapters between ASM and the Java class-file API
License:        Apache-2.0
URL:            https://github.com/raphw/asm-jdk-bridge
VCS:            git:https://github.com/raphw/asm-jdk-bridge.git
#!RemoteAsset:  sha256:dbb6f838e4564b311c90a48fc4a447951577b025479fa1099acecde0a4f7782d
Source0:        %{url}/archive/refs/tags/asm-jdk-bridge-parent-%{version}.tar.gz#/asm-jdk-bridge-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.ow2.asm:asm) >= 9.11
BuildRequires:  mvn(org.ow2.asm:asm-util)

%description
ASM JDK Bridge implements adapters that translate between ASM visitors and
the OpenJDK class-file API. The JAR contains the Java 24 implementation
and a module descriptor for Java 9 and later.

%prep
%autosetup -n asm-jdk-bridge-asm-jdk-bridge-parent-%{version}
# Remove the external publication parent and its release-only targets.
%pom_remove_parent
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin org.sonatype.central:central-publishing-maven-plugin
%pom_remove_plugin :maven-source-plugin asm-jdk-bridge
%mvn_compat_version 'codes.rafael.asmjdkbridge:*' "" %{version} 0.0.13
%mvn_package :asm-jdk-bridge-test __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
