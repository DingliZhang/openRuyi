# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jdependency
Version:        2.15
Release:        %autorelease
Summary:        Java bytecode dependency analysis library
License:        Apache-2.0
URL:            https://github.com/tcurdt/jdependency
VCS:            git:https://github.com/tcurdt/jdependency.git
#!RemoteAsset:  sha256:33c98ddd23872d2896afae885c49999027ba07cfc85115a9b23d82db0e3c694e
Source0:        https://github.com/tcurdt/jdependency/archive/refs/tags/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.ow2.asm:asm-util)

%description
JDependency analyzes compiled Java classes and JARs to determine which
classes and packages they reference.

%prep
%autosetup -n %{name}-%{name}-%{version}
# Test fixture preparation is unused when test compilation is skipped.
%pom_remove_plugin :maven-antrun-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-shade-plugin
%pom_remove_plugin org.jacoco:jacoco-maven-plugin
%pom_remove_plugin org.sonatype.central:central-publishing-maven-plugin

%build
%mvn_build -j -f

%install
%mvn_install

%check
jar tf target/%{name}-%{version}.jar > jar-contents
grep -Fx 'org/vafer/jdependency/Clazzpath.class' jar-contents

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
