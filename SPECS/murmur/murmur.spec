# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           murmur
Version:        1.0.0
Release:        %autorelease
Summary:        Java implementations of MurmurHash
License:        Apache-2.0
URL:            https://github.com/sangupta/murmur
VCS:            git:https://github.com/sangupta/murmur.git
#!RemoteAsset:  sha256:817ca0470f851e48961f0c53d5db3927d287cc097c6b9b116a5dfda27ab9910f
Source0:        https://codeload.github.com/sangupta/murmur/tar.gz/refs/tags/murmur-%{version}#/murmur-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Murmur provides Java implementations of the non-cryptographic
MurmurHash algorithms used for deterministic hashing and partitioning.

%prep
%autosetup -n murmur-murmur-%{version}

# The upstream license notice is included in the README.
sed -n '/^License/,$p' README.md > LICENSE
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_xpath_set pom:configuration/pom:source 8
%pom_xpath_set pom:configuration/pom:target 8

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
