# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-dependency-tree
Version:        3.3.0
Release:        %autorelease
Summary:        Apache Maven dependency tree and graph APIs
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-dependency-tree/
VCS:            git:https://github.com/apache/maven-dependency-tree.git
#!RemoteAsset:  sha256:c9504b1b310c3d99832a36c84a119b681d38b7d1541bc22c4cd934699f18f592
Source0:        https://archive.apache.org/dist/maven/shared/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  unzip

%description
The Apache Maven Dependency Tree library builds graphs and trees for
resolving and inspecting Maven project dependencies.

%prep
%autosetup

# The ASF parent temporarily omits the remote resources plugin in the candidate.
%pom_remove_plugin org.apache.rat:apache-rat-plugin
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
