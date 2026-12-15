# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           open-json
Version:        1.8
Release:        %autorelease
Summary:        Java API for parsing and writing JSON
License:        Apache-2.0
URL:            https://github.com/tdunning/open-json
VCS:            git:https://github.com/tdunning/open-json.git
#!RemoteAsset:  sha256:3f7c00a4f1e7807a2a46a5ec38b513529386167eec59a68fb2ce3baa6153ba0e
Source0:        https://codeload.github.com/tdunning/open-json/tar.gz/refs/tags/json-%{version}#/open-json-json-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
Open JSON provides an implementation of the org.json API, including
objects, arrays and a tokenizer for parsing and generating JSON text.

%prep
%autosetup -n open-json-json-%{version}
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
