# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           minlog
Version:        1.3.1
Release:        %autorelease
Summary:        Lightweight Java logging library
License:        BSD-3-Clause
URL:            https://github.com/EsotericSoftware/minlog
VCS:            git:https://github.com/EsotericSoftware/minlog.git
#!RemoteAsset:  sha256:c047b812802e2ed60fb62984927055f33c4bf2800f5afeda7a2d797a88e8ef58
Source0:        https://codeload.github.com/EsotericSoftware/minlog/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
MinLog provides a small logging API with configurable logging levels
and a replaceable log handler.

%prep
%autosetup -n %{name}-%{name}-%{version}
# The release contains a single production class and no test sources.
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_dep junit:junit
%pom_xpath_remove 'pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-jar-plugin"]/pom:executions'
%pom_xpath_inject '//pom:instructions' '<Automatic-Module-Name>com.esotericsoftware.minlog</Automatic-Module-Name>'

%files -f .mfiles
%doc README.md
%license license.txt

%changelog
%autochangelog
