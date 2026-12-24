# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           micrometer-context-propagation
Version:        1.2.1
Release:        %autorelease
Summary:        Context propagation across Java execution models
License:        Apache-2.0
URL:            https://github.com/micrometer-metrics/context-propagation
VCS:            git:https://github.com/micrometer-metrics/context-propagation.git
#!RemoteAsset:  sha256:b0a23303c7db83012eafe7c0f4819f254a2ae58a8ea0966e38f6798229c89aa4
Source0:        https://codeload.github.com/micrometer-metrics/context-propagation/tar.gz/refs/tags/v%{version}#/context-propagation-%{version}.tar.gz
#!RemoteAsset:  sha256:6897193b22c0c5198afbd541e6ae4d82f1b6881dd8f26b4bb2a72baf62b47aef
Source1:        https://maven.aliyun.com/repository/central/io/micrometer/context-propagation/%{version}/context-propagation-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Micrometer Context Propagation captures and restores thread-local state as
work moves between threads and reactive contexts.

%prep
%autosetup -n context-propagation-%{version}
mv context-propagation/src .
cp -p %{SOURCE1} pom.xml
%pom_add_dep org.slf4j:slf4j-api:any:provided

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
