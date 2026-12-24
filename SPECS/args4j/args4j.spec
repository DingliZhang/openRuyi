# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           args4j
Version:        2.37
Release:        %autorelease
Summary:        Annotation-based command line option parser for Java
License:        MIT
URL:            https://github.com/kohsuke/args4j
VCS:            git:https://github.com/kohsuke/args4j.git
#!RemoteAsset:  sha256:b338c81c7012b546fcb84dbd0ca1b427537cfb8a3764edcd30a47c2bfa80f597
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
# Source and Javadoc attachments are published by the upstream release build.
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_xpath_remove "pom:modules/pom:module[.!='args4j']"

%files -f .mfiles
%doc README.md
%license LICENSE args4j/LICENSE.txt

%changelog
%autochangelog
