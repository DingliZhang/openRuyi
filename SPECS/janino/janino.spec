# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           janino
Version:        3.1.12
Release:        %autorelease
Summary:        Embeddable Java compiler and common compiler API
License:        BSD-3-Clause
URL:            https://janino-compiler.github.io/janino/
VCS:            git:https://github.com/janino-compiler/janino.git
#!RemoteAsset:  sha256:41379b2d5f310e6808ef047101a742a1ad31503bbd78a2fbe9b8ca7cf851f46c
Source0:        https://codeload.github.com/janino-compiler/janino/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  janino-parent/pom.xml
BuildOption(build):  -Dmaven.compiler.source=8
BuildOption(build):  -Dmaven.compiler.target=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.ant:ant)

%description
Janino compiles Java expressions, scripts and compilation units at run
time. The common compiler API supports both Janino and the JDK compiler.

%prep
%autosetup
rm -f janino/lib/*.jar
%pom_remove_plugin :nexus-staging-maven-plugin janino-parent
%pom_remove_plugin :maven-jarsigner-plugin janino-parent
%pom_remove_plugin :maven-source-plugin janino-parent
%pom_remove_plugin :maven-javadoc-plugin janino-parent
%pom_disable_module ../commons-compiler-tests janino-parent

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
