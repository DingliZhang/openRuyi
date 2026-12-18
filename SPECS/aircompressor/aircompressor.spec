# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aircompressor
Version:        2.0.3
Release:        %autorelease
Summary:        Java compression codecs for data processing
License:        Apache-2.0
URL:            https://github.com/airlift/aircompressor
VCS:            git:https://github.com/airlift/aircompressor.git
#!RemoteAsset:  sha256:f4c81b304386077e35ef4f6904c42312c2e4b8ae6de4e3875d38c479c7e37ec4
Source0:        https://codeload.github.com/airlift/aircompressor/tar.gz/refs/tags/%{version}#/aircompressor-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)

%description
Aircompressor provides Java implementations of compression algorithms
including LZ4, LZO, Snappy and Zstandard, with Hadoop codec adapters.

%prep
%autosetup
rm .mvn/maven.config
%pom_remove_parent
%pom_xpath_remove pom:build
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']"
# The adapter API is part of Hadoop Common. Use it directly in place of the Trino repack.
%pom_change_dep io.trino.hadoop:hadoop-apache org.apache.hadoop:hadoop-common:any:provided
%pom_xpath_inject pom:properties "<maven.compiler.release>11</maven.compiler.release>"

%files -f .mfiles
%doc README.md
%license license.txt notice.md

%changelog
%autochangelog
