# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           junitparams
Version:        1.1.1
Release:        %autorelease
Summary:        Parameterized tests for JUnit 4
License:        Apache-2.0
URL:            https://github.com/Pragmatists/JUnitParams
VCS:            git:https://github.com/Pragmatists/JUnitParams.git
#!RemoteAsset:  sha256:458fc35c5dfa5f32e44e52be592cd17486775bda2632ff10e98ec3c509dd78d8
Source0:        https://codeload.github.com/Pragmatists/JUnitParams/tar.gz/refs/tags/JUnitParams-%{version}#/JUnitParams-%{version}.tar.gz
# Refresh cached descriptions after filtering and test JUnit 4.13 diagnostics.
Patch2000:      2000-refresh-filtered-description.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:9)

%description
JUnitParams lets JUnit 4 run a single test with different inputs
supplied by annotations, provider methods or files.

%prep
%autosetup -n JUnitParams-JUnitParams-%{version} -p1
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
sed -i 's|<source>1.6</source>|<source>8</source>|; s|<target>1.6</target>|<target>8</target>|' pom.xml

%files -f .mfiles
%doc README.md RELEASES.md
%license LICENSE.txt

%changelog
%autochangelog
