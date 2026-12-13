# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Includes the upstream JDK 25 layout and test changes from CODETOOLS-7904136.
%global commit db2cc744485031c8149991a004ab02f2ea9b24dd

Name:           jol
Version:        0.18~20260121gitdb2cc74
Release:        %autorelease
Summary:        Java Object Layout tools
License:        GPL-2.0-only AND GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://openjdk.org/projects/code-tools/jol/
VCS:            git:https://github.com/openjdk/jol.git
#!RemoteAsset:  sha256:396dfdfeec364de6d8be43d0e2a1041ca0eb775eed7da9933f4e1b3315b32e1e
Source0:        https://codeload.github.com/openjdk/jol/tar.gz/%{commit}#/jol-%{commit}.tar.gz
Patch2000:      2000-use-junit-for-approved-graphs.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.sf.jopt-simple:jopt-simple)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
JOL reports Java object layouts and memory footprints. This package
contains the Maven parent for the Java Object Layout tools.

%package core
Summary:        Object layout analysis library for Java

%description core
The core library inspects object headers, field offsets, alignment and
object graphs in a running JVM.

%package cli
Summary:        Command-line tools for Java object layout analysis

%description cli
The JOL command-line tools display layouts for classes and instances.

%prep
%autosetup -n jol-%{commit} -p1
# The original approval library compares text independently of CRLF or LF.
sed -i 's/\r$//' jol-core/src/test/java/org/openjdk/jol/ljv/approvals/*.approved.txt
%pom_remove_dep :approvaltests jol-core
%pom_add_dep org.apache.commons:commons-lang3::test jol-core
%pom_xpath_set pom:project/pom:version %{version}
%pom_xpath_set pom:project/pom:parent/pom:version %{version} jol-core jol-cli
%pom_disable_module jol-benchmarks
%pom_disable_module jol-samples
%pom_remove_plugin :maven-source-plugin jol-core jol-cli
%pom_remove_plugin :maven-javadoc-plugin jol-core jol-cli
%pom_remove_plugin :maven-license-plugin jol-core jol-cli

%build -p
%mvn_package :jol-core core
%mvn_package :jol-cli cli
%mvn_package :jol-cli:jar:full: cli

%install -a
%jpackage_script org.openjdk.jol.Main '' '' jol/jol-cli:jol/jol-core:jopt-simple/jopt-simple jol true

%files -f .mfiles
%doc README.md
%license LICENSE THIRD-PARTY

%files core -f .mfiles-core
%license LICENSE THIRD-PARTY

%files cli -f .mfiles-cli
%license LICENSE THIRD-PARTY
%{_bindir}/jol

%changelog
%autochangelog
