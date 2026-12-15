# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           apache-commons-cli
Version:        1.10.0
Release:        %autorelease
Summary:        Java command-line argument parser
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-cli/
VCS:            git:https://github.com/apache/commons-cli.git
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:01bcf8861f9620fd6ea21be0edd5611a099cbf072c12c2ed7a2bba3b51dcd8f6
Source0:        %{fedora_source}/commons-cli.tar.zst/sha512/804ce8173d346fc14773a99542ef2697a75201921b43dfc9e415ad8a7799e72b1ca06ba4a20a557274630f32a3bf12b124b7cd45d6b9242c16e7a34f32fc090a/commons-cli.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.mockito:mockito-core)
%endif

%description
Java command-line argument parser.

%prep
%autosetup -n downstream/commons-cli -p1

%mvn_alias : org.apache.commons:commons-cli

# The examples use Commons Text, which is unnecessary for the CLI library.
%pom_remove_dep org.apache.commons:commons-text
rm -r src/test/java/org/apache/commons/cli/example
rm src/test/java/org/apache/commons/cli/help/HelpFormatterTest.java
%pom_add_dep org.apache.commons:commons-lang3:3.19.0:test

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
