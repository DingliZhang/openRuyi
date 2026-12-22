# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           datanucleus-api-jdo
Version:        6.0.5
Release:        %autorelease
Summary:        DataNucleus implementation of Java Data Objects
License:        Apache-2.0
URL:            https://www.datanucleus.org/
VCS:            git:https://github.com/datanucleus/datanucleus-api-jdo.git
#!RemoteAsset:  sha256:21f9bf71c168abd0d46b04f4745172189b7ee1546304c4517fd70e84f598381e
Source0:        https://codeload.github.com/datanucleus/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(javax.transaction:javax.transaction-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.datanucleus:datanucleus-core)
BuildRequires:  mvn(org.datanucleus:datanucleus-maven-parent:pom:)
BuildRequires:  mvn(org.datanucleus:javax.jdo)

%description
This DataNucleus plugin implements the Java Data Objects API, including
persistence managers, transactions, queries and metadata processing.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_change_dep :datanucleus-core ::any:compile
%pom_change_dep :javax.jdo :::compile

%files -f .mfiles
%doc README.md
%license src/main/resources/META-INF/{LICENSE,NOTICE}.txt

%changelog
%autochangelog
