# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 1.0-1

Name:           jcip-annotations
Version:        1.0.1
Release:        %autorelease
Summary:        Annotations for documenting thread safety in Java
License:        Apache-2.0
URL:            https://github.com/stephenc/jcip-annotations
VCS:            git:https://github.com/stephenc/jcip-annotations.git
#!RemoteAsset:  sha256:57d47e633507ce6e039dd52752720fdc96262093d58e1f43a117a995e312cf09
Source0:        https://codeload.github.com/stephenc/jcip-annotations/tar.gz/refs/tags/%{name}-%{upstream_version}#/%{name}-%{name}-%{upstream_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
These annotations mark Java types that are immutable, thread-safe or
unsafe for concurrent use and identify the locks that guard shared state.

%prep
%autosetup -n %{name}-%{name}-%{upstream_version}
%pom_xpath_remove 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:source'
%pom_xpath_remove 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:target'

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
