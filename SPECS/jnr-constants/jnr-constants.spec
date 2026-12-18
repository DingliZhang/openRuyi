# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jnr-constants
Version:        0.10.4
Release:        %autorelease
Summary:        Platform constants for the Java Native Runtime
License:        Apache-2.0 OR LGPL-3.0-or-later
URL:            https://github.com/jnr/jnr-constants
VCS:            git:https://github.com/jnr/jnr-constants.git
#!RemoteAsset:  sha256:607fbef99d16a485a69b52cd6c5e07d0c9dc9f22a3ce0266c12fdfa90a15577a
Source0:        https://codeload.github.com/jnr/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JNR Constants provides Java access to operating system constants, including
error numbers, socket options, and file flags.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
