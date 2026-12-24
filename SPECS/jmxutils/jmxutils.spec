# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit fd4242f1fed643772984b4b55e09221a19cc617b

Name:           jmxutils
Version:        1.29
Release:        %autorelease
Summary:        Annotations and exporters for Java management beans
License:        Apache-2.0
URL:            https://github.com/martint/jmxutils
VCS:            git:https://github.com/martint/jmxutils.git
#!RemoteAsset:  sha256:e6fc3743aff1f0341b48e10dfb4ba3e3ea98efdf79a161527d84b5cc11519d70
Source0:        https://codeload.github.com/martint/jmxutils/tar.gz/%{commit}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:failureaccess)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)

%description
JMX Utilities exposes methods and attributes of application objects as
managed beans using annotations and a configurable exporter.

%prep
%autosetup -n jmxutils-%{commit}
# Use the offline XMvn settings and skip the Njord deployment extension.
rm .mvn/maven.config
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-javadoc-plugin
# Guava distributes its future helpers separately. Relocate them together.
%pom_add_dep com.google.guava:failureaccess:any
%pom_xpath_inject 'pom:artifactSet/pom:includes' '<include>com.google.guava:failureaccess</include>'
%pom_xpath_set pom:createSourcesJar false

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
