# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap with the Maven plugin and shared-library generation toolchain.
%bcond bootstrap 1

Name:           maven-dependency-tree
Version:        3.2.1
Release:        %autorelease
Summary:        Apache Maven dependency tree artifact
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-dependency-tree/
VCS:            git:https://github.com/apache/maven-dependency-tree.git
#!RemoteAsset:  sha256:91adaf6bc2e04575288c35681cad3bc9766fa24f5194cc10990991bcd703b24b
Source0:        https://maven.aliyun.com/repository/central/org/apache/maven/shared/%{name}/%{version}/%{name}-%{version}-source-release.zip
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
BuildRequires:  unzip
%else
BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:45)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.eclipse.aether:aether-api)
BuildRequires:  mvn(org.eclipse.aether:aether-util)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%endif

%description
Apache Maven dependency tree artifact, originally part of maven-shared.

%prep
%autosetup -p1 -n %{name}-%{version}
%pom_xpath_set pom:project/pom:parent/pom:version 45 pom.xml
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :maven-invoker-plugin

%build
%mvn_build -j -- -Dmaven.test.skip=true

%install
%mvn_install

%check
jar tf target/%{name}-%{version}.jar | grep -Fx 'org/apache/maven/shared/dependency/graph/DependencyGraphBuilder.class'

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
