# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Upstream release commit for 1.0.6.
%global commit 5e354d659e4320d154b3f1fbff24c89c1ba48987

Name:           jdisasm
Version:        1.0.6
Release:        %autorelease
Summary:        Java class file disassembler
License:        BSD-3-Clause
URL:            https://github.com/aunkrig/jdisasm
VCS:            git:https://github.com/aunkrig/jdisasm.git
#!RemoteAsset:  sha256:91285bed6dcd6eeff4e38342f1ddadef56df48e41d48e5192a99908d3b6eb2bc
Source0:        https://codeload.github.com/aunkrig/jdisasm/tar.gz/%{commit}#/%{name}-%{commit}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  jdisasm/pom.xml
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(de.unkrig.commons:commons-nullanalysis)
BuildRequires:  mvn(de.unkrig.commons:commons-junit4)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
JDisasm decodes Java class files and displays JVM instructions, constant
pool entries, signatures and debugging information.

%prep
%autosetup -n %{name}-%{commit}
%pom_remove_plugin :nexus-staging-maven-plugin jdisasm
%pom_remove_plugin :maven-source-plugin jdisasm
%pom_remove_plugin :maven-javadoc-plugin jdisasm
# The launcher uses system libraries in place of the standalone assembly.
%pom_remove_plugin :maven-assembly-plugin jdisasm

%install -a
%jpackage_script de.unkrig.jdisasm.Disassembler "" "" jdisasm/jdisasm:unkrig-commons/commons-nullanalysis jdisasm true

%files -f .mfiles
%doc README.md
%license LICENSE
%{_bindir}/jdisasm

%changelog
%autochangelog
