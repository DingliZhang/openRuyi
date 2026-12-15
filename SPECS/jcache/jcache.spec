# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jcache
Version:        1.1.1
Release:        %autorelease
Summary:        Java Caching API and service provider interfaces
License:        Apache-2.0
URL:            https://github.com/jsr107/jsr107spec
VCS:            git:https://github.com/jsr107/jsr107spec.git
#!RemoteAsset:  sha256:bebbf3450f9c78b70e33204e42279e2e261d4f7e695e231b242564371883c22c
Source0:        https://codeload.github.com/jsr107/jsr107spec/tar.gz/refs/tags/%{version}#/jsr107spec-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(javax.enterprise:cdi-api:2)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JSR 107 defines standard Java interfaces for managing caches, accessing
entries, handling events and integrating cache providers.

%prep
%autosetup -n jsr107spec-%{version}
# The caching annotations use javax.enterprise.util.Nonbinding.
%pom_change_dep javax.enterprise:cdi-api ::2
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-clover2-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
