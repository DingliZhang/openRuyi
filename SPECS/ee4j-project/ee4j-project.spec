# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ee4j-project
Version:        1.0.8
Release:        %autorelease
Summary:        Eclipse EE4J parent POMs
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://projects.eclipse.org/projects/ee4j
VCS:            git:https://github.com/eclipse-ee4j/ee4j.git
#!RemoteAsset:  sha256:f22e799f428f957084e956347fbb096747b7bb70764729ed6150f8cd2bef1ac9
Source0:        https://codeload.github.com/eclipse-ee4j/ee4j/tar.gz/refs/tags/%{version}#/ee4j-%{version}.tar.gz
# Messaging and HK2 use the published 1.0.5 POM. Its deploy configuration
# differs from the repository tag.
#!RemoteAsset:  sha256:916b4794d8d8220a59a3fdf6a64dbe794aeb23395e888b81ae36a9b5a2c591a6
Source5:        https://maven.aliyun.com/repository/central/org/eclipse/ee4j/project/1.0.5/project-1.0.5.pom#/ee4j-1.0.5.pom
# Activation and JAXB API inherit the 1.0.6 plugin configuration.
#!RemoteAsset:  sha256:4e7d8329d8da7dcf30779d824241be145f27108932f5a5a24eb907677bc8d72d
Source6:        https://raw.githubusercontent.com/eclipse-ee4j/ee4j/1.0.6/parent/pom.xml#/ee4j-1.0.6.pom
# Activation 2 and XML Binding 4 have different parent plugin management.
#!RemoteAsset:  sha256:825379934a1cf29249f349f2d18adaf79a7b2cb2dbe231518974e1ee70941c17
Source9:        https://raw.githubusercontent.com/eclipse-ee4j/ee4j/1.0.9/parent/pom.xml#/ee4j-1.0.9.pom
#!RemoteAsset:  sha256:eb47739b93270674c159a344e3d0066e6028133fcec0c58fb5924a39cf2d5707
Source10:       https://raw.githubusercontent.com/eclipse-ee4j/ee4j/2.0.6/parent/pom.xml#/ee4j-2.0.6.pom
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local

%description
Shared project metadata and Maven build settings for Eclipse EE4J
projects including Jakarta Messaging and XML Binding.

%prep
%autosetup -n ee4j-%{version}

%build
%mvn_compat_version org.eclipse.ee4j:project:pom:%{version} "" %{version}
%mvn_compat_version org.eclipse.ee4j:project:pom:1.0.5 1.0.5
%mvn_compat_version org.eclipse.ee4j:project:pom:1.0.6 1.0.6
%mvn_compat_version org.eclipse.ee4j:project:pom:1.0.9 1.0.9
%mvn_compat_version org.eclipse.ee4j:project:pom:2.0.6 2.0.6
%mvn_artifact -Dtype=pom %{SOURCE9}
%mvn_artifact -Dtype=pom %{SOURCE10}
%mvn_artifact -Dtype=pom %{SOURCE5}
%mvn_artifact -Dtype=pom %{SOURCE6}
%mvn_artifact -Dtype=pom parent/pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
