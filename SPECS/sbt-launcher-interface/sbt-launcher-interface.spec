# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           sbt-launcher-interface
Version:        1.4.4
Release:        %autorelease
Summary:        Java interfaces for applications launched by sbt
License:        Apache-2.0
URL:            https://github.com/sbt/launcher
VCS:            git:https://github.com/sbt/launcher.git
#!RemoteAsset:  sha256:78f2afda720faedc1aa577e5e43b3de4f013a9cc9cf1e8bdd495e9dd3d9d9b95
Source0:        https://codeload.github.com/sbt/launcher/tar.gz/refs/tags/v%{version}#/launcher-v%{version}.tar.gz
#!RemoteAsset:  sha256:e259f51112945677c3712cc701018f6f664630a493197c7d2d7b5c3b2091a2d4
Source1:        https://maven.aliyun.com/repository/central/org/scala-sbt/launcher-interface/%{version}/launcher-interface-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local

%description
The launcher interface defines application entry points, class loaders,
repositories and Scala providers used by sbt and Zinc.

%prep
%autosetup -n launcher-%{version}/launcher-interface
cp -p %{SOURCE1} pom.xml
cp -p ../LICENSE .
mv NOTICE NOTICE-interface
cp -p ../NOTICE .
# Follow the resource generator in project/Util.scala with a reproducible timestamp.
timestamp=$(date -u -r src/main/java +%%Y%%m%%dT%%H%%M%%S)
mkdir -p src/main/resources
printf 'version=%%s\ntimestamp=%%s\n' '%{version}' "$timestamp" > src/main/resources/sbt.launcher.version.properties

%files -f .mfiles
%license LICENSE NOTICE NOTICE-interface

%changelog
%autochangelog
