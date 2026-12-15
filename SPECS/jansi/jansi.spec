# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           jansi
Version:        2.4.0
Release:        %autorelease
Summary:        ANSI terminal output for Java applications
License:        Apache-2.0
URL:            https://fusesource.github.io/jansi/
VCS:            git:https://github.com/fusesource/jansi.git
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:d7f3886fde937ade724796a9d5690ac08b4a3a490387668585e70f0793ff83fa
Source0:        %{fedora_source}/jansi.tar.zst/sha512/fb0c49496fd3f1ec493ffa5e24fd9da951c6b4af0e3193274338e2993ec77e03835db845b2d25cec899d5acd77f93ab19f7bc4667b9b0c4213376f267f99da7e/jansi.tar.zst
BuildArch:      noarch
# JPB downstream patch for the Java fallback.
# https://github.com/fedora-java/javapackages-bootstrap/blob/1.28.0/patches/jansi/0001-Remove-native-code.patch
Patch0:         2000-build-java-fallback.patch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.fusesource:fusesource-pom:pom:)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.moditect:moditect-maven-plugin)
%endif

%description
ANSI terminal output for Java applications.

%prep
%autosetup -n downstream/jansi -p1

# The offline Maven toolchain uses Jansi's Java fallback.
%pom_xpath_remove "pom:build/pom:extensions"
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :exec-maven-plugin
%pom_remove_dep info.picocli:picocli-codegen
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-javadoc-plugin

%build
%mvn_build -j -- -Dmaven.compiler.release=8

%install
%mvn_install

%files -f .mfiles
%license license.txt

%changelog
%autochangelog
