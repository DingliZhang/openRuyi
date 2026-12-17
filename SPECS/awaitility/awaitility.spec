# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           awaitility
Version:        4.3.0
Release:        %autorelease
Summary:        Java DSL for coordinating asynchronous operations
License:        Apache-2.0
URL:            https://github.com/awaitility/awaitility
VCS:            git:https://github.com/awaitility/awaitility.git
#!RemoteAsset:  sha256:970936de229c235f0fd93bf717c421fdb0731698681fe67e00e426697e337083
Source0:        https://codeload.github.com/awaitility/awaitility/tar.gz/refs/tags/awaitility-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :awaitility
BuildOption(build):  -am

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Awaitility offers a fluent API for waiting for asynchronous operations,
with configurable timeouts, conditions and polling strategies.

%prep
%autosetup -n awaitility-awaitility-%{version}
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
