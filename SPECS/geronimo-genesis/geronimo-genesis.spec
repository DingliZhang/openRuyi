# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           geronimo-genesis
Version:        2.4
Release:        %autorelease
Summary:        Apache Geronimo build parents, assembly descriptors and Enforcer rules
License:        Apache-2.0
URL:            https://github.com/apache/geronimo-genesis
VCS:            git:https://github.com/apache/geronimo-genesis.git
#!RemoteAsset:  sha256:4afb3fd5bc88b716d1e0456a0663170923d1aaa0a96c23bffe63a55b6b34c337
Source0:        https://maven.aliyun.com/repository/central/org/apache/geronimo/genesis/genesis/%{version}/genesis-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.apache.maven.enforcer:enforcer-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)

%description
Genesis defines the parent POMs used by Apache Geronimo and XBean.
It includes build configuration checks and the source release descriptors.

%prep
%autosetup -n genesis-%{version}
# ValidateConfiguration uses the Enforcer expression API and no Maven 2
# project classes. Keep that rule in the same reactor as its consumers.
%pom_change_dep org.apache.maven:maven-project org.eclipse.sisu:org.eclipse.sisu.plexus:any:provided genesis-enforcer-rules
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :ianal-maven-plugin genesis-default-flava
%pom_remove_plugin -r -f :maven-javadoc-plugin genesis-default-flava

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
