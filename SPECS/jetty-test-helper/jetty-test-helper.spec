# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jetty-test-helper
Version:        5.9
Release:        %autorelease
Summary:        JUnit helpers for testing Eclipse Jetty
License:        EPL-1.0 OR Apache-2.0
URL:            https://jetty.org/
VCS:            git:https://github.com/jetty/jetty.toolchain.git
#!RemoteAsset:  sha256:f8ad47f89367db7b037d4f3024e2181bf8b5f44ad842fea51de3d6dcd9962132
Source0:        https://codeload.github.com/jetty/jetty.toolchain/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)

%description
Jetty's shared JUnit extensions, fixtures, filesystem helpers and matchers.

%prep
%autosetup -n jetty-toolchain-%{name}-%{version}

# Select the released test helper from the upstream toolchain reactor.
%pom_xpath_remove 'pom:project/pom:modules/pom:module[text()!="jetty-test-helper"]'
%pom_xpath_remove pom:project/pom:profiles
%pom_remove_parent jetty-test-helper
%pom_xpath_inject pom:project '<groupId>org.eclipse.jetty.toolchain</groupId>' jetty-test-helper
%pom_remove_plugin :maven-source-plugin jetty-test-helper
%pom_remove_plugin :maven-javadoc-plugin jetty-test-helper
%pom_remove_plugin :maven-remote-resources-plugin jetty-test-helper
%pom_remove_plugin :maven-pmd-plugin jetty-test-helper
%pom_remove_plugin :license-maven-plugin jetty-test-helper

resources=jetty-artifact-remote-resources/src/main/resources
install -Dpm 0644 "$resources/META-INF/LICENSE" jetty-test-helper/src/main/resources/META-INF/LICENSE
install -Dpm 0644 "$resources/META-INF/NOTICE.txt" jetty-test-helper/src/main/resources/META-INF/NOTICE.txt
install -Dpm 0644 "$resources/about.html" jetty-test-helper/src/main/resources/about.html

%mvn_package :jetty-toolchain-build-crutch __noinstall

%files -f .mfiles
%license jetty-test-helper/src/main/resources/META-INF/LICENSE
%license jetty-test-helper/src/main/resources/META-INF/NOTICE.txt

%changelog
%autochangelog
