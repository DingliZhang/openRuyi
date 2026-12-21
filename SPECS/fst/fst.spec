# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           fst
Version:        3.0.3
Release:        %autorelease
Summary:        Fast Serialization library for Java objects
License:        Apache-2.0
URL:            https://github.com/RuedigerMoeller/fast-serialization
VCS:            git:https://github.com/RuedigerMoeller/fast-serialization.git
# The release commit identifies version 3.0.3 in pom.xml.
%global commit  e8da5591daa09452791dcd992ea4f83b20937be7
#!RemoteAsset:  sha256:bdb392e9e783addbee8c340abdf1641278316fd5e8c6d3ab05080c32fe392489
Source0:        https://codeload.github.com/RuedigerMoeller/fast-serialization/tar.gz/%{commit}#/fast-serialization-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Use the standard JDK file mapping and cleanup APIs.
Patch0:         2000-use-jdk-file-mapping.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=22

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.objenesis:objenesis)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
FST serializes Java objects using a compact binary format. It includes
configurable class registration, object graph handling, JSON support
and off-heap storage utilities.

%prep
%autosetup -n fast-serialization-%{commit} -p1
rm -rf lib
# The standard foreign memory API needs no incubator module.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:compilerArgs"
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_xpath_remove pom:verbose

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
