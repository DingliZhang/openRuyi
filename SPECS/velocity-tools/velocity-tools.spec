# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           velocity-tools
Version:        3.1
Release:        %autorelease
Summary:        Generic template tools for Apache Velocity
License:        Apache-2.0
URL:            https://velocity.apache.org/tools/
VCS:            git:https://github.com/apache/velocity-tools.git
#!RemoteAsset:  sha256:334b4a81808a09beda5b2e6ca56aa76cb33d599ebde8cd400d684a8cf9fe1f1a
Source0:        https://codeload.github.com/apache/velocity-tools/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Select the installed engine for the complete generic tools module.
Patch2000:      2000-test-generic-tools-with-distribution-velocity.patch

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :velocity-tools-generic
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.cliftonlabs:json-simple)
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-digester3)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.apache.velocity:velocity-master:pom:4)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
This package provides Apache Velocity generic tools for string formatting,
dates, numbers, escaping, configuration, and processing XML and JSON
templates. The generic tools work in standalone Java applications.

%prep
%autosetup -N
sed -i 's/\r$//' pom.xml velocity-tools-generic/pom.xml
%autopatch -p1
install -Dpm 0644 LICENSE velocity-tools-generic/src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE velocity-tools-generic/src/main/resources/META-INF/NOTICE

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
