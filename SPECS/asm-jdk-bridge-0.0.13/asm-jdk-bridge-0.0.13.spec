# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           asm-jdk-bridge-0.0.13
Version:        0.0.13
Release:        %autorelease
Summary:        Adapters between ASM and the Java class-file API
License:        Apache-2.0
URL:            https://github.com/raphw/asm-jdk-bridge
#!RemoteAsset:  sha256:799034b4a7aca1674bf0448e6a1c5866a48d58b2d8d7f1adfb91a3e723172b3d
Source0:        %{url}/archive/refs/tags/asm-jdk-bridge-parent-%{version}.tar.gz#/asm-jdk-bridge-%{version}.tar.gz
# Backport upstream handling of JDK 25 custom Code attributes.
# https://github.com/raphw/asm-jdk-bridge/commit/b837bcf1c4dc025a0845a3b6cb9930b8181c1ba1
Patch0:         2000-handle-jdk25-custom-code-attributes.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.ow2.asm:asm:9.10.1)
BuildRequires:  mvn(org.ow2.asm:asm-util:9.10.1)

%description
ASM JDK Bridge implements adapters that translate between ASM visitors and
the OpenJDK class-file API. The JAR contains the Java 24 implementation
and a module descriptor for Java 9 and later.

%prep
%autosetup -n asm-jdk-bridge-asm-jdk-bridge-parent-%{version} -p1
# Remove the external publication parent and its release-only targets.
%pom_remove_parent
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin org.sonatype.central:central-publishing-maven-plugin
%pom_remove_plugin :maven-source-plugin asm-jdk-bridge
%pom_change_dep org.ow2.asm:asm org.ow2.asm:asm:9.10.1 asm-jdk-bridge
%pom_change_dep org.ow2.asm:asm org.ow2.asm:asm:9.10.1 asm-jdk-bridge-test
%pom_change_dep org.ow2.asm:asm-util org.ow2.asm:asm-util:9.10.1:test asm-jdk-bridge-test
%mvn_compat_version codes.rafael.asmjdkbridge:asm-jdk-bridge %{version}
%mvn_compat_version codes.rafael.asmjdkbridge:asm-jdk-bridge-parent %{version}
%mvn_package :asm-jdk-bridge-test __noinstall

%check
jar tf asm-jdk-bridge/target/asm-jdk-bridge-%{version}.jar \
    | grep -Fx 'META-INF/versions/9/module-info.class'
jar tf asm-jdk-bridge/target/asm-jdk-bridge-%{version}.jar \
    | grep -Fx 'META-INF/versions/24/codes/rafael/asmjdkbridge/JdkClassReader.class'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
