# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jmxutils
Version:        1.19
Release:        %autorelease
Summary:        Annotations and exporters for Java management beans
License:        Apache-2.0
URL:            https://github.com/martint/jmxutils
VCS:            git:https://github.com/martint/jmxutils.git
#!RemoteAsset:  sha256:146ae8541fd5b31f3b9a2dae454d8d87a972b7a8e954170673bed30913406c92
Source0:        https://codeload.github.com/martint/jmxutils/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:failureaccess)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(com.thoughtworks.paranamer:paranamer)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)

%description
JMX Utilities exposes methods and attributes of application objects as
managed beans using annotations and a configurable exporter.

%prep
%autosetup
%pom_remove_plugin :maven-source-plugin
# Guice incorporates the multibindings extension since version 4.2.
%pom_remove_dep com.google.inject.extensions:guice-multibindings
# Guava distributes its future helpers separately. Relocate them together.
%pom_add_dep com.google.guava:failureaccess:any
%pom_xpath_inject 'pom:artifactSet/pom:includes' '<include>com.google.guava:failureaccess</include>'
%pom_xpath_set pom:createSourcesJar false

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
