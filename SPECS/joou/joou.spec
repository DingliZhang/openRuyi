# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           joou
Version:        0.9.6
Release:        %autorelease
Summary:        Unsigned integer types for Java
License:        Apache-2.0
URL:            https://github.com/jOOQ/jOOU
VCS:            git:https://github.com/jOOQ/jOOU.git
#!RemoteAsset:  sha256:99a688624a8e5886c6a39ce503a4d5200fe8f9cdbac8937cac5237e673e58477
Source0:        https://codeload.github.com/jOOQ/jOOU/tar.gz/refs/tags/version-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  jOOU/pom.xml

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)

%description
jOOU provides immutable unsigned byte, short, integer and long types
with arithmetic, conversion and comparison operations for Java.

%prep
%autosetup -n jOOU-version-%{version}
# Calcite and Avatica request the Java 6 coordinate. The modular build
# exposes the same public classes and methods on the system JDK.
%mvn_alias org.jooq:joou org.jooq:joou-java-6

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
