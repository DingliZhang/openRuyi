# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap with the Maven plugin and shared-library generation toolchain.
%bcond bootstrap 1

Name:           maven-dependency-analyzer
Version:        1.13.2
Release:        %autorelease
Summary:        Apache Maven dependency analyzer
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-dependency-analyzer/
VCS:            git:https://github.com/apache/maven-dependency-analyzer.git
#!RemoteAsset:  sha256:27c67ec8f81bd3bdb860f4a15d9cf785de01fef655d22f9b55d379a70408ed3d
Source0:        https://maven.aliyun.com/repository/central/org/apache/maven/shared/%{name}/%{version}/%{name}-%{version}-source-release.zip
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
BuildRequires:  unzip
%else
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:45)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%endif

%description
Analyzes project bytecode for undeclared or unused Maven dependencies.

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
jar tf target/%{name}-%{version}.jar | grep -Fx 'org/apache/maven/shared/dependency/analyzer/ProjectDependencyAnalyzer.class'

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
