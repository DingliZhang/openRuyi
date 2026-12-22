# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           commonmark-java
Version:        0.33.0
Release:        %autorelease
Summary:        CommonMark parser and renderers for Java
License:        BSD-2-Clause
URL:            https://github.com/commonmark/commonmark-java
VCS:            git:https://github.com/commonmark/commonmark-java.git
#!RemoteAsset:  sha256:7784827e2af26395350939fb946fe1c95824149aca002ebfc80e1e22150c2269
Source0:        https://codeload.github.com/commonmark/commonmark-java/tar.gz/refs/tags/commonmark-parent-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.nibor.autolink:autolink)

%description
CommonMark Java parses Markdown documents into syntax trees and
renders them as HTML, Markdown or plain text. The extension modules
include GitHub tables, footnotes, automatic links and task lists.

%prep
%autosetup -n commonmark-java-commonmark-parent-%{version}
%pom_disable_module commonmark-integration-test
%pom_disable_module commonmark-test-util
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :spotless-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
