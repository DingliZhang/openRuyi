# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           sbt-test-interface
Version:        1.0
Release:        %autorelease
Summary:        Java interfaces for integrating test frameworks with SBT
License:        BSD-3-Clause
URL:            https://github.com/sbt/test-interface
VCS:            git:https://github.com/sbt/test-interface.git
#!RemoteAsset:  sha256:dcb96a4905b1671db1e462435b9d58d984258d26b826d31076fcb43166541a53
Source0:        https://codeload.github.com/sbt/test-interface/tar.gz/refs/tags/v%{version}#/test-interface-v%{version}.tar.gz
#!RemoteAsset:  sha256:61ba06a9d0c226e10f048004fcebfb300fdd9b077d05ed502e9875324c8b762e
Source1:        https://maven.aliyun.com/repository/central/org/scala-sbt/test-interface/%{version}/test-interface-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local

%description
The SBT test interface defines the protocol used by Java and Scala test
frameworks to discover suites, run tasks and report results.

%prep
%autosetup -n test-interface-%{version}
cp -p %{SOURCE1} pom.xml
# This Java API bootstraps ScalaTest. Its own Scala specs use an obsolete
# ScalaTest snapshot built for Scala 2.10.
%pom_remove_dep org.scalatest:scalatest_2.10

%files -f .mfiles
%doc README
%license LICENSE

%changelog
%autochangelog
