# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           datanucleus-javax-jdo
Version:        3.2.1
Release:        %autorelease
Summary:        DataNucleus Java Data Objects API
License:        Apache-2.0
URL:            https://www.datanucleus.org/
VCS:            git:https://github.com/datanucleus/javax.jdo.git
#!RemoteAsset:  sha256:3a1c90b58f4a27f5fd3d0b2a25d6e97ce94a58063f8325f3730426075f28422b
Source0:        https://codeload.github.com/datanucleus/javax.jdo/tar.gz/refs/tags/javax.jdo-%{version}#/javax.jdo-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# PersistenceManagerFactory is a JNDI object and does not extend java.rmi.Remote.
Patch0:         2000-use-jndi-persistence-manager-factory.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(javax.transaction:javax.transaction-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.datanucleus:datanucleus-maven-parent:pom:)

%description
The Java Data Objects API defines persistence, queries, transactions
and metadata for Java objects independent of the datastore.

%prep
%autosetup -p1 -n javax.jdo-javax.jdo-%{version}
%pom_remove_dep :glassfish-corba-omgapi

%files -f .mfiles
%doc README.md
%license src/main/resources/META-INF/LICENSE.txt

%changelog
%autochangelog
