# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The first candidate build supplies the dependency needed to build Maven Shade.
%bcond unshaded 1

Name:           jdependency
Version:        2.17
Release:        %autorelease
Summary:        Java bytecode dependency analysis library
License:        Apache-2.0
URL:            https://github.com/tcurdt/jdependency
VCS:            git:https://github.com/tcurdt/jdependency.git
#!RemoteAsset:  sha256:ee1275cc7bbd4a52c7516038eb25e17c8745a66564b7159eedb6ec80d91983db
Source0:        https://github.com/tcurdt/jdependency/archive/refs/tags/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.ow2.asm:asm-util)
%if %{with unshaded}
BuildRequires:  unzip
%else
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
%endif

%description
JDependency analyzes compiled Java classes and JARs to determine which
classes and packages they reference.

%prep
%autosetup -n %{name}-%{name}-%{version}

%pom_remove_plugin org.sonatype.central:central-publishing-maven-plugin
%pom_remove_plugin org.jacoco:jacoco-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin

%if %{with unshaded}
# Preserve the unit-test fixtures prepared by the upstream AntRun execution.
%pom_remove_plugin :maven-antrun-plugin
%pom_remove_plugin :maven-shade-plugin
fixture_directory=target/test-working-directory
install -d "$fixture_directory"
cp -p src/test/resources/*.jar "$fixture_directory/"
for fixture in jar1 jar2 jar1-missing jar3using1 asm-6.0_BETA; do
    unzip -q "$fixture_directory/$fixture.jar" -d "$fixture_directory/$fixture"
done
%endif

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
