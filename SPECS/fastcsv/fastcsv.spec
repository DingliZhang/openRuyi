# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           fastcsv
Version:        4.4.1
Release:        %autorelease
Summary:        CSV reader and writer for Java
License:        MIT
URL:            https://github.com/osiegmar/FastCSV
VCS:            git:https://github.com/osiegmar/FastCSV.git
#!RemoteAsset:  sha256:55872cddf6e210f1d512858240c662188d6e925fbaeb277c8d79723da0f6d85b
Source0:        https://codeload.github.com/osiegmar/FastCSV/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:f2c43aa122df898537fad37c04385c91b05d71cdd49821a54454e4a06091ba1b
Source1:        https://maven.aliyun.com/repository/central/de/siegmar/fastcsv/%{version}/fastcsv-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
FastCSV reads and writes CSV records, including quoted fields, headers
and custom separators, using streaming or callback APIs.

%prep
%autosetup -n FastCSV-%{version}
cp -p %{SOURCE1} pom.xml
mkdir -p src
cp -a lib/src/main src/

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
