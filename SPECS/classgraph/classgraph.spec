# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           classgraph
Version:        6.0.3
Release:        %autorelease
Summary:        Classpath and Java module path scanner
License:        MIT
URL:            https://github.com/classgraph/classgraph
VCS:            git:https://github.com/classgraph/classgraph.git
#!RemoteAsset:  sha256:7b97c31b17d6bf21cd5f0449c0d6dacc31c7af0e235681cf1a686e4f0ed0431b
Source0:        https://codeload.github.com/classgraph/classgraph/tar.gz/refs/tags/classgraph-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -P!nullcheck

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.jspecify:jspecify)

%description
ClassGraph inspects class files and resources on the classpath and
module path without loading the classes themselves.

%prep
%autosetup -n %{name}-%{name}-%{version}
# The optional Narcissus driver is loaded reflectively when present.
%pom_remove_dep io.github.toolfactory:narcissus classgraph-base
sed -i '/requires static io.github.toolfactory.narcissus;/d' classgraph-base/src/main/java/module-info.java
# Use the distribution compiler, excluding upstream formatting and publication.
%pom_remove_plugin :formatter-maven-plugin . classgraph-bom
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-antrun-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin

%files -f .mfiles
%doc README.md
%license LICENSE-ClassGraph.txt

%changelog
%autochangelog
