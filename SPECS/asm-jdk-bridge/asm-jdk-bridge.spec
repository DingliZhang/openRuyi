# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           asm-jdk-bridge
Version:        0.0.10
Release:        %autorelease
Summary:        Adapters between ASM and the Java class-file API
License:        Apache-2.0
URL:            https://github.com/raphw/asm-jdk-bridge
#!RemoteAsset:  sha256:1bc90509f89d74d80316cccdf0e7fcc870d2f3847e294945d2d9da7013630f32
Source0:        %{url}/archive/refs/tags/asm-jdk-bridge-parent-%{version}.tar.gz#/%{name}-%{version}.tar.gz
# Backport upstream handling of custom Code attributes on JDK 25.
# https://github.com/raphw/asm-jdk-bridge/commit/b837bcf1c4dc025a0845a3b6cb9930b8181c1ba1
Patch0:         2000-handle-jdk25-custom-code-attributes.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-util)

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
