# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           auto
Version:        1.11.0
Release:        %autorelease
Summary:        Java code generation utilities
License:        Apache-2.0
URL:            https://github.com/google/auto
VCS:            git:https://github.com/google/auto.git
#!RemoteAsset:  sha256:d285d0638f62f8b87012bd2f608e8f06fd0133b24673a58c13a4b7ec393743d3
Source0:        https://codeload.github.com/google/auto/tar.gz/refs/tags/auto-value-%{version}#/auto-auto-value-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -f value/annotations/pom.xml -Dmaven.compiler.release=8

BuildRequires:  maven-local

%description
Google Auto provides Java utilities for compile-time code generation.

%package value-annotations
Summary:        Annotations for AutoValue classes and builders

%description value-annotations
The AutoValue annotations describe immutable value classes, builders and
extensions. The annotations can be used without the annotation processor.

%prep
%autosetup -n auto-auto-value-%{version}
# The annotations have no dependencies on the parent reactor or its ITs.
%pom_remove_parent value/annotations
%pom_xpath_inject pom:project '<groupId>com.google.auto.value</groupId>' value/annotations
%pom_remove_plugin :maven-invoker-plugin value/annotations

%build -p
%mvn_package :auto-value-annotations value-annotations

%files value-annotations -f .mfiles-value-annotations
%doc README.md
%license LICENSE

%changelog
%autochangelog
