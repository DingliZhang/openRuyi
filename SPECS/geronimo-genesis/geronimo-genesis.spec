# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           geronimo-genesis
Version:        2.3
Release:        %autorelease
Summary:        Apache Geronimo build parents, assembly descriptors and Enforcer rules
License:        Apache-2.0
URL:            https://github.com/apache/geronimo-genesis
VCS:            git:https://github.com/apache/geronimo-genesis.git
#!RemoteAsset:  sha256:9d055cf8fd3310a169c9bba16e5c2884ff8da83ce7afc34b0deb094fff9e4485
Source0:        https://codeload.github.com/apache/geronimo-genesis/tar.gz/refs/tags/genesis-%{version}#/%{name}-genesis-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:18)
BuildRequires:  mvn(org.apache.maven.enforcer:enforcer-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)

%description
Genesis defines the parent POMs used by Apache Geronimo and XBean.
It includes build configuration checks and the source release descriptors.

%prep
%autosetup -n %{name}-genesis-%{version}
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
