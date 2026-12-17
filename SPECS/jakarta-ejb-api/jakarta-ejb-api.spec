# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-ejb-api
Version:        4.0.1
Release:        %autorelease
Summary:        Jakarta Enterprise Beans API
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/jakartaee/enterprise-beans
VCS:            git:https://github.com/jakartaee/enterprise-beans.git
#!RemoteAsset:  sha256:89573ad558555611b99cd4b4e5cf0fa0c7fbd94ed4f5a54d2d6f64c9478a5bc1
Source0:        https://codeload.github.com/jakartaee/enterprise-beans/tar.gz/refs/tags/%{version}-RELEASE#/enterprise-beans-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-api)
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api:2)

%description
Jakarta Enterprise Beans defines the interfaces for transactional
components, asynchronous invocation and container-managed services.

%prep
%autosetup -n enterprise-beans-%{version}-RELEASE
# Build the API separately from the specification, TCK and release tooling.
cp -p api/pom.xml .
mv api/src .
%pom_xpath_remove '/pom:project/pom:build|/pom:project/pom:parent'
%pom_change_dep jakarta.transaction:jakarta.transaction-api ::2
# The Jakarta Transactions module requires jakarta.cdi transitively.
%pom_add_dep jakarta.enterprise:jakarta.enterprise.cdi-api:any:provided

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
