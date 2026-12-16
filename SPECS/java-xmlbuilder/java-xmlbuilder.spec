# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-xmlbuilder
Version:        1.2
Release:        %autorelease
Summary:        Fluent XML builder for Java
License:        Apache-2.0
URL:            https://github.com/jmurty/java-xmlbuilder
VCS:            git:https://github.com/jmurty/java-xmlbuilder.git
#!RemoteAsset:  sha256:306fa8750685120d965f353fcd157a36458f908ae1de3ebf8ca80a6a8054aa93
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
