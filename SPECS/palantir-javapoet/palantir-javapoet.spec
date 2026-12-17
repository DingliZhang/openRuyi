# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           palantir-javapoet
Version:        0.10.0
Release:        %autorelease
Summary:        Java source code generation library
License:        Apache-2.0
URL:            https://github.com/palantir/javapoet
VCS:            git:https://github.com/palantir/javapoet.git
#!RemoteAsset:  sha256:15d4d2abcf9f6df5713a70ac409efc913c8ee2f50a6406ce2aef251ca0ef8a5e
Source0:        https://codeload.github.com/palantir/javapoet/tar.gz/refs/tags/%{version}#/javapoet-%{version}.tar.gz
#!RemoteAsset:  sha256:25d9fd18b7637c9ac6492b45de3adad600ef7f6c1309e1488ba5877599ef8aa2
Source1:        https://maven.aliyun.com/repository/central/com/palantir/javapoet/javapoet/%{version}/javapoet-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
The Palantir fork of JavaPoet builds Java source files from models of
types, methods and fields. It supports annotation processors and ahead-of-
time code generation.

%prep
%autosetup -n javapoet-%{version}
mv javapoet/src .
cp -p %{SOURCE1} pom.xml
# The Gradle publication records a dependency on the aggregation project.
%pom_remove_dep com.palantir.javapoet:javapoet-root

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
