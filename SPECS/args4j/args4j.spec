# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           args4j
Version:        2.33
Release:        %autorelease
Summary:        Annotation-based command line option parser for Java
License:        MIT
URL:            https://github.com/kohsuke/args4j
VCS:            git:https://github.com/kohsuke/args4j.git
#!RemoteAsset:  sha256:b4305ca1ff31d3492dd93770f302242c2bf536b440bca24b2580646b184a3733
Source0:        https://codeload.github.com/kohsuke/args4j/tar.gz/refs/tags/args4j-site-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Args4j maps command line options and arguments to annotated fields and
methods of a Java object.

%prep
%autosetup -n args4j-args4j-site-%{version}
%pom_remove_parent
%pom_xpath_remove "pom:modules/pom:module[.!='args4j']"

%files -f .mfiles
%doc README.md
%license LICENSE args4j/LICENSE.txt

%changelog
%autochangelog
