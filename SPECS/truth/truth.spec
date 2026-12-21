# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           truth
Version:        1.4.5
Release:        %autorelease
Summary:        Java assertions for unit tests
License:        Apache-2.0
URL:            https://truth.dev/
VCS:            git:https://github.com/google/truth.git
#!RemoteAsset:  sha256:5c427468b5ea38f29cc3c79e1647a2dd9c8c51b5fe37b330a4072572202bfa95
Source0:        https://codeload.github.com/google/truth/tar.gz/refs/tags/v%{version}#/truth-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.guava:guava-testlib)
BuildRequires:  mvn(com.google.j2objc:j2objc-annotations)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
Truth provides fluent assertions for Java tests. Its core API supports
collections, strings, exceptions, numeric values and custom subjects.

%prep
%autosetup -n truth-%{version}
# Build the core JVM library and its JUnit suite. The optional extensions
# and GWT builds target additional runtimes.
%pom_disable_module extensions
%pom_add_dep com.google.j2objc:j2objc-annotations::provided core
%pom_xpath_inject pom:testExcludes '<testExclude>**/gwt/**</testExclude>' core
%pom_remove_dep :gwt-user core
%pom_remove_dep org.gwtproject:gwt-dev core
%pom_remove_dep :guava-gwt core
%pom_remove_plugin :gwt-maven-plugin core
%pom_remove_plugin :maven-antrun-plugin core
%pom_remove_plugin :build-helper-maven-plugin core
%pom_remove_plugin :animal-sniffer-maven-plugin core
%pom_xpath_remove 'pom:execution[pom:id="attach-gwt-sources"]' core

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
