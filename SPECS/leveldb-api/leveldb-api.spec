# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           leveldb-api
Version:        0.12
Release:        %autorelease
Summary:        Java API for LevelDB key-value stores
License:        Apache-2.0
URL:            https://github.com/dain/leveldb
VCS:            git:https://github.com/dain/leveldb.git
#!RemoteAsset:  sha256:12bb89a947b4aa56b168b0d68c1adbb94e02cb8f9dce192f17fe877af88f61ee
Source0:        https://codeload.github.com/dain/leveldb/tar.gz/refs/tags/%{version}#/leveldb-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
This package defines the Java interfaces for LevelDB, including database
handles, snapshots, iterators and batched writes. It can be used with
the native LevelDB implementation through LevelDB JNI.

%prep
%autosetup -n leveldb-%{version}

# The API has no external dependencies. The native binding provides
# the implementation used by Hadoop and Spark.
%pom_remove_parent
%pom_disable_module leveldb
%pom_disable_module leveldb-benchmark
%pom_remove_plugin :maven-checkstyle-plugin

%files -f .mfiles
%doc README.md
%license license.txt notice.md

%changelog
%autochangelog
