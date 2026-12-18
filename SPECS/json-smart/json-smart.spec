# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           json-smart
Version:        2.6.1
Release:        %autorelease
Summary:        JSON parser and writer for Java
License:        Apache-2.0
URL:            https://github.com/netplex/json-smart-v2
VCS:            git:https://github.com/netplex/json-smart-v2.git
#!RemoteAsset:  sha256:61848a4d194eaf07f873710ff94f1bb38de2bf6654c1042da5e85dd6bda5b672
Source0:        https://codeload.github.com/netplex/json-smart-v2/tar.gz/refs/tags/v%{version}#/json-smart-v2-v%{version}.tar.gz
Source1:        json-smart-reactor.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
JSON Smart parses and writes JSON and maps JSON values to Java objects.

%package -n accessors-smart
Summary:        Java bean accessors generated with ASM

%description -n accessors-smart
Accessors Smart generates bytecode to read and write Java bean properties.

%package action
Summary:        JSON tree traversal and path operations

%description action
These actions traverse JSON trees to locate, copy, retain or remove values
selected by their paths.

%prep
%autosetup -n json-smart-v2-%{version}
cp -p %{SOURCE1} pom.xml
for module in accessors-smart json-smart json-smart-action; do
    %pom_remove_plugin :central-publishing-maven-plugin "$module"
    %pom_remove_plugin :maven-source-plugin "$module"
    %pom_remove_plugin :maven-javadoc-plugin "$module"
    %pom_remove_plugin :spotless-maven-plugin "$module"
    %pom_add_dep org.junit.jupiter:junit-jupiter-engine::test "$module"
done
%pom_remove_plugin :jacoco-maven-plugin accessors-smart json-smart
%mvn_package :json-smart-reactor __noinstall
%mvn_package :accessors-smart accessors
%mvn_package :json-smart-action action

%files -f .mfiles
%doc README.md
%license LICENSE

%files -n accessors-smart -f .mfiles-accessors
%license LICENSE

%files action -f .mfiles-action
%license LICENSE

%changelog
%autochangelog
