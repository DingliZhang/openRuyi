# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           testng-ant
Version:        1.0.0
Release:        %autorelease
Summary:        Apache Ant task for TestNG
License:        Apache-2.0
URL:            https://github.com/testng-team/testng-ant
VCS:            git:https://github.com/testng-team/testng-ant.git
#!RemoteAsset:  sha256:97177e81a1b23c8b94f39c2cb924f6f49c910781a74d52e16a3970b36c8ff0e6
Source0:        https://codeload.github.com/testng-team/testng-ant/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=11

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.ant:ant-testutil)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-testng)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.testng:testng)
Requires:       mvn(org.apache.ant:ant)
Requires:       mvn(org.testng:testng)

%description
This task runs TestNG suites from Ant build files and passes the selected
classes, listeners and reporting options to TestNG.

%prep
%autosetup
# Surefire chooses the test provider from the installed TestNG version.
testng_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.testng:testng)')"
%pom_xpath_set "pom:dependency[pom:artifactId='testng']/pom:version" "$testng_version"

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
