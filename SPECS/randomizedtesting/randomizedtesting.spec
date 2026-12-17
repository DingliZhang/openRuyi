# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           randomizedtesting
Version:        2.9.2
Release:        %autorelease
Summary:        Randomized JUnit test runner
License:        Apache-2.0
URL:            https://github.com/randomizedtesting/randomizedtesting
VCS:            git:https://github.com/randomizedtesting/randomizedtesting.git
#!RemoteAsset:  sha256:06286a5acb07f5020387051e49fc21017f95defe45abfa3333ab04ff2b439616
Source0:        https://codeload.github.com/randomizedtesting/randomizedtesting/tar.gz/refs/tags/release/%{version}#/randomizedtesting-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :randomizedtesting-runner
BuildOption(build):  -am

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.assertj:assertj-core)

%description
RandomizedTesting provides a JUnit runner with reproducible random seeds,
test isolation, parameterized tests and thread leak detection. The Lucene
test framework uses this runner.

%prep
%autosetup -n randomizedtesting-release-%{version}
%pom_remove_plugin :maven-site-plugin
# The API lint plugin checks the project against its release policy.
%pom_remove_plugin de.thetaphi:forbiddenapis randomized-runner

sed -i 's/\r$//' CHANGES.txt README.txt

%files -f .mfiles
%doc README.txt CHANGES.txt
%license LICENSE.txt

%changelog
%autochangelog
