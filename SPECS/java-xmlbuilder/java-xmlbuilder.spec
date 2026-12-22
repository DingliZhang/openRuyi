# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-xmlbuilder
Version:        1.3
Release:        %autorelease
Summary:        Fluent XML builder for Java
License:        Apache-2.0
URL:            https://github.com/jmurty/java-xmlbuilder
VCS:            git:https://github.com/jmurty/java-xmlbuilder.git
#!RemoteAsset:  sha256:98df7d04a734e6b13afad2dd03ca0edd3710b0a0a116a856cf626a915f51062d
Source0:        https://codeload.github.com/jmurty/java-xmlbuilder/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(net.iharder:base64)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
XMLBuilder builds XML documents with chained Java calls and supports
escaping, namespace handling and direct access to the backing DOM.

%prep
%autosetup -n java-xmlbuilder-%{version}
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE-2.0.txt

%changelog
%autochangelog
