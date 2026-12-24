# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-diff-utils
Version:        4.18
Release:        %autorelease
Summary:        Library for computing and applying differences between sequences
License:        Apache-2.0
URL:            https://github.com/java-diff-utils/java-diff-utils
VCS:            git:https://github.com/java-diff-utils/java-diff-utils.git
#!RemoteAsset:  sha256:60db0941c44ace3d40666c990e5edc27ba915620b6df184b88d5b36182cb9820
Source0:        https://codeload.github.com/java-diff-utils/java-diff-utils/tar.gz/refs/tags/%{name}-parent-%{version}#/%{name}-%{name}-parent-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# The Scala compiler uses the standalone implementation. JGit is a separate adapter.
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  java-diff-utils
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)

%description
Java Diff Utils compares sequences, computes patches and reads and writes
unified diffs. It can also generate side-by-side views of text changes.

%prep
%autosetup -n %{name}-%{name}-parent-%{version}
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :spotless-maven-plugin

%files -f .mfiles
%doc README.md CHANGELOG.md
%license LICENSE

%changelog
%autochangelog
