# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jboss-jdk-misc
Version:        3.Final
Release:        %autorelease
Summary:        Compile-time declarations for JDK internal APIs
License:        Apache-2.0
URL:            https://github.com/jboss/jdk-misc
VCS:            git:https://github.com/jboss/jdk-misc.git
#!RemoteAsset:  sha256:671e2fe1ac79aae4ecc1d2c7d0fdc39e6b98c05006d96da03439dae929bd2a40
Source0:        https://codeload.github.com/jboss/jdk-misc/tar.gz/refs/tags/%{version}#/jdk-misc-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)

%description
JBoss JDK Misc supplies compile-time declarations for applications using
internal JDK APIs when targeting older Java releases. The running JVM
provides the actual implementations.

%prep
%autosetup -n jdk-misc-%{version}
cp -p %{SOURCE1} LICENSE-2.0.txt

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
