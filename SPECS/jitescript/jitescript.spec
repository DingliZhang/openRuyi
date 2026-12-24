# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jitescript
Version:        0.4.3
Release:        %autorelease
Summary:        Java bytecode generation API based on ASM
License:        Apache-2.0
URL:            https://github.com/qmx/jitescript
VCS:            git:https://github.com/qmx/jitescript.git
#!RemoteAsset:  sha256:db78bdbea0aac0da905b6da159868e68c20ee6966f8d4c828f65c537c55b0933
Source0:        https://codeload.github.com/qmx/jitescript/tar.gz/refs/tags/jitescript-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JiteScript provides a Java API for defining classes and emitting JVM
bytecode. It builds on the ASM bytecode library and its tree API.

%prep
%autosetup -n jitescript-jitescript-%{version}
# WebDAV is only used for publishing releases.
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_remove_dep junit:junit
%pom_remove_dep org.easytesting:fest-assert
%pom_remove_plugin :maven-license-plugin
%pom_remove_plugin :maven-release-plugin

# ASM now publishes its core and tree classes in separate modules.
%pom_change_dep org.ow2.asm:asm-all org.ow2.asm:asm:any
%pom_add_dep org.ow2.asm:asm-tree
# Infer List<AnnotationNode> from the typed fields in current ASM.
sed -i '/[.]visibleAnnotations =/s/ArrayList<VisibleAnnotation>/ArrayList<>/' \
    src/main/java/me/qmx/jitescript/{Field,Method}Definition.java

# Use the oldest Java source level supported by the default JDK.
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 1.8
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 1.8

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
