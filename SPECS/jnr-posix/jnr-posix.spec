# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jnr-posix
Version:        3.2.9
Release:        %autorelease
Summary:        POSIX system calls for Java
License:        EPL-2.0 OR GPL-2.0-only OR LGPL-2.1-only
URL:            https://github.com/jnr/jnr-posix
VCS:            git:https://github.com/jnr/jnr-posix.git
#!RemoteAsset:  sha256:f226d97ce47c12b1b1f172988395fbe137e87c9bee3014c96b10cd7764abaaca
Source0:        https://codeload.github.com/jnr/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.jnr:jnr-constants)
BuildRequires:  mvn(com.github.jnr:jnr-ffi)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.4)
BuildRequires:  mvn(com.github.jnr:jnr-parent:pom:)

%description
JNR POSIX provides Java bindings to operating system functions for files,
processes, signals, users, and groups. It uses JNR FFI for native calls.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-javadoc-plugin
# Release 11 exposes sun.misc.Signal in jdk.unsupported. Build this class
# with its peers instead of invoking the upstream JDK 8 toolchain.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:executions"

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
