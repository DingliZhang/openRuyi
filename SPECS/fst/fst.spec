# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           fst
Version:        2.50
Release:        %autorelease
Summary:        Fast Serialization library for Java objects
License:        Apache-2.0
URL:            https://github.com/RuedigerMoeller/fast-serialization
VCS:            git:https://github.com/RuedigerMoeller/fast-serialization.git
#!RemoteAsset:  sha256:d948b06d5f9e8d16a056f8ad41bdc29bdec099129de3370cd2533b633d3f5c5b
Source0:        https://codeload.github.com/RuedigerMoeller/fast-serialization/tar.gz/refs/tags/v%{version}#/fast-serialization-v%{version}.tar.gz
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
%autosetup -n fast-serialization-%{version} -p1
rm -rf lib
# DeepEquals is used exclusively by the upstream tests.
%pom_remove_dep com.cedarsoftware:java-util
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_xpath_remove pom:verbose

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
