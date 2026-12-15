# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-pickle
Version:        1.5
Release:        %autorelease
Summary:        Python pickle serialization for Java
License:        MIT
URL:            https://github.com/irmen/pickle
VCS:            git:https://github.com/irmen/pickle.git
#!RemoteAsset:  sha256:5e42965a77b56208b65ed9622aa77204f7e2ffc6ac6d59eab2b06e7b34ffbf0e
Source0:        https://codeload.github.com/irmen/pickle/tar.gz/refs/tags/pickle-%{version}#/pickle-pickle-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
This library reads and writes Python pickle streams from Java.
Spark uses it for object exchange between Python and the JVM.

%prep
%autosetup -n pickle-pickle-%{version}
cp -a java/src java/pom.xml .

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
