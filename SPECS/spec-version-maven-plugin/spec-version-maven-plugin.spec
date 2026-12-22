# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           spec-version-maven-plugin
Version:        2.2
Release:        %autorelease
Summary:        Maven plugin for deriving Java specification metadata
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/eclipse-ee4j/glassfish-spec-version-maven-plugin
VCS:            git:https://github.com/eclipse-ee4j/glassfish-spec-version-maven-plugin.git
#!RemoteAsset:  sha256:53c9a72d4e4e792d72dc39195783094eb92e9558d550958ffc68f9a91bcd0430
Source0:        https://codeload.github.com/eclipse-ee4j/glassfish-spec-version-maven-plugin/tar.gz/refs/tags/%{version}#/glassfish-spec-version-maven-plugin-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  java-devel
# Jakarta JSON feeds the JavaParser dependency of the compiler plugin.
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
%endif
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)

%description
This plugin calculates specification and implementation versions for
Java and Jakarta API modules and validates the resulting manifest entries.

%prep
%autosetup -n glassfish-%{name}-%{version}
# Mojo and Parameter are CLASS-retained annotations. They generate
# descriptors at build time and do not belong on the plugin class path.
%pom_xpath_inject 'pom:dependency[pom:artifactId="maven-plugin-annotations"]' '<scope>provided</scope>'
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :glassfish-copyright-maven-plugin
%pom_remove_plugin :build-helper-maven-plugin
%pom_remove_plugin :maven-invoker-plugin
%if %{with bootstrap}
# The enforcer plugin is itself built with the system Maven toolchain.
%pom_remove_plugin :maven-enforcer-plugin
%endif

chmod a-x LICENSE.md NOTICE.md

%build
%mvn_build -j -f -- -DskipSBOM

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
