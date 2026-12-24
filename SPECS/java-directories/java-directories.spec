# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-directories
Version:        26
Release:        %autorelease
Summary:        Standard data and configuration paths for Java
License:        MPL-2.0
URL:            https://github.com/dirs-dev/directories-jvm
VCS:            git:https://github.com/dirs-dev/directories-jvm.git
#!RemoteAsset:  sha256:3ffca23b3afb676d71ebbdaa394d489fde8ff064cfec514bae9d21beaabc67de
Source0:        https://codeload.github.com/dirs-dev/directories-jvm/tar.gz/c1511762b2806fc45bb0a5380807b516ba4388e3#/java-directories-%{version}.tar.gz
#!RemoteAsset:  sha256:fc8de7fc66b072f4f6d5b36febbb99c750c6ef92715625f5a3d8499405a94682
Source1:        https://maven.aliyun.com/repository/central/dev/dirs/directories/%{version}/directories-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
Directories supplies platform-specific locations for configuration files,
data, application state and caches in Java applications.

%prep
%autosetup -n directories-jvm-c1511762b2806fc45bb0a5380807b516ba4388e3
cp -p %{SOURCE1} pom.xml
%pom_xpath_remove "pom:dependency[pom:scope='test']"

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
